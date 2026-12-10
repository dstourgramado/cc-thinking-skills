#!/usr/bin/env python3
"""Install one reviewed thinking skill without modifying the source catalog.

Python 3.10+; PyYAML only for checking host-normalized metadata.
No network access or shell execution.
Saving personal skills is a separate host-managed operation.
"""

import argparse
import hashlib
import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
ROUTER = "thinking-model-router"
CLAUDE_INVOCATION = (
    "The router outputs bare slugs (e.g. `id: five-whys-plus`). Invoke a routed "
    "skill with the Skill tool using the exact ID `thinking-skills:thinking-<slug>` "
    "— never invent a slug not cited in Procedure. `NONE` means no invocation."
)
CODEX_INVOCATION = (
    "The router outputs bare slugs (e.g. `id: five-whys-plus`). Resolve each "
    "route to the exact skill name `thinking-<slug>` and read its installed "
    "SKILL.md before applying it. Use the advertised skill location; if absent, "
    "match the exact `name` frontmatter under the personal-skills root "
    "`${CODEX_HOME:-$HOME/.codex}/skills/remote-skills/*/SKILL.md` or the chosen "
    "`.agents/skills/*/SKILL.md`. Directory names can change after installation; "
    "do not assume they equal skill names. Never use Claude's plugin namespace, "
    "invent a skill, or treat an unavailable skill as loaded. `NONE` means no invocation."
)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def metadata_matches(actual: bytes, expected: bytes) -> bool:
    if actual == expected:
        return True
    try:
        import yaml
    except ImportError as error:
        raise ValueError("PyYAML is required to check host-normalized metadata") from error
    try:
        observed, wanted = yaml.safe_load(actual), yaml.safe_load(expected)
        if not isinstance(observed, dict):
            return False
        # The host may normalize YAML, add icons, and list supported products.
        # Only the fields authored by this adapter are asserted here.
        return all(
            isinstance(observed.get(section), dict)
            and all(
                type(observed[section].get(key)) is type(value)
                and observed[section].get(key) == value
                for key, value in fields.items()
            )
            for section, fields in wanted.items()
        )
    except (yaml.YAMLError, AttributeError, TypeError):
        return False


def read_source(name: str) -> tuple[bytes, str, str]:
    if not re.fullmatch(r"thinking-[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("Invalid skill name")
    path = REPO / "skills" / name / "SKILL.md"
    if path.is_symlink():
        raise ValueError("Source skill must not be a symlink")
    original = path.read_bytes()
    text = original.decode("utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, re.S)
    if not match:
        raise ValueError("Invalid source frontmatter")
    fields = {}
    for line in match[1].splitlines():
        key, value = line.split(":", 1)
        if key in fields:
            raise ValueError("Duplicate source frontmatter key")
        fields[key] = value.strip()
    if set(fields) != {"name", "description", "disable-model-invocation"}:
        raise ValueError("Unexpected source frontmatter: review before adapting")
    if fields["name"] != name or fields["disable-model-invocation"] != "true":
        raise ValueError("Source identity/manual-only policy changed")
    description = fields["description"]
    if description.startswith("'") and description.endswith("'"):
        description = description[1:-1].replace("''", "'")
    elif description.startswith('"'):
        description = json.loads(description)
    if not description or len(description) > 200:
        raise ValueError("Invalid source description")
    return original, description, match[2]


def files_for(name: str, revision: str) -> dict[str, bytes]:
    if not re.fullmatch(r"[a-f0-9]{40}", revision):
        raise ValueError("Supply the reviewed full source commit SHA")
    original, description, body = read_source(name)
    if name == ROUTER:
        if body.count(CLAUDE_INVOCATION) != 1:
            raise ValueError("Router invocation changed: review the adapter")
        body = body.replace(CLAUDE_INVOCATION, CODEX_INVOCATION)
    skill = f"---\nname: {name}\ndescription: {json.dumps(description, ensure_ascii=False)}\n---\n{body}"
    title = "Raciocínio lógico avançado" if name == ROUTER else re.search(r"^# (.+)$", body, re.M).group(1)
    short = f"Apply {name.removeprefix('thinking-').replace('-', ' ')} reasoning"
    if len(short) < 25:
        short += " framework"
    prompt = f"Use ${name} to analyze this problem and report the decision, evidence, and next action."
    metadata = (
        "interface:\n"
        f"  display_name: {json.dumps(title)}\n"
        f"  short_description: {json.dumps(short)}\n"
        f"  default_prompt: {json.dumps(prompt)}\n"
        "policy:\n"
        f"  allow_implicit_invocation: {'true' if name == ROUTER else 'false'}\n"
    )
    provenance = {
        "repository": "https://github.com/dstourgramado/cc-thinking-skills",
        "revision": revision,
        "source_path": f"skills/{name}/SKILL.md",
        "source_sha256": digest(original),
        "license_sha256": digest((REPO / "LICENSE").read_bytes()),
        "adaptations": [
            "Translate manual-only Claude frontmatter to Codex agents/openai.yaml policy",
            *(["Resolve routed Codex skills by exact frontmatter name"] if name == ROUTER else []),
        ],
    }
    return {
        "SKILL.md": skill.encode(),
        "agents/openai.yaml": metadata.encode(),
        "references/original.md": original,
        "LICENSE": (REPO / "LICENSE").read_bytes(),
        "provenance.json": (json.dumps(provenance, indent=2) + "\n").encode(),
    }


def locate(root: Path, name: str) -> Path:
    matches = []
    for candidate in root.glob("*/SKILL.md"):
        if re.search(rf"^name: {re.escape(name)}$", candidate.read_text(), re.M):
            matches.append(candidate.parent)
    if len(matches) > 1:
        raise ValueError(f"Duplicate installed skill: {name}")
    if list((root / "uninstalled").glob("*/SKILL.md")):
        for candidate in (root / "uninstalled").glob("*/SKILL.md"):
            if re.search(rf"^name: {re.escape(name)}$", candidate.read_text(), re.M):
                raise ValueError(f"Skill already exists but is disabled: {name}")
    return matches[0] if matches else root / name


def install(root: Path, name: str, revision: str, check: bool = False) -> Path:
    expected = files_for(name, revision)
    target = locate(root, name)
    if target.is_symlink():
        raise ValueError("Refusing symlink destination")
    if check or (target / "SKILL.md").exists():
        for relative, content in expected.items():
            path = target / relative
            actual = path.read_bytes()
            matches = metadata_matches(actual, content) if relative == "agents/openai.yaml" else actual == content
            if path.is_symlink() or not matches:
                raise ValueError(f"Installed content differs: {path}; preserve and review before updating")
        return target
    if target.exists() and any(target.iterdir()):
        raise ValueError(f"Refusing to overwrite existing files: {target}")
    target.mkdir(parents=True, exist_ok=True)
    for relative, content in expected.items():
        path = target / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as stream:
            stream.write(content)
    return target


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--skill", required=True)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    print(install(args.root.expanduser().absolute(), args.skill, args.revision, args.check))


if __name__ == "__main__":
    main()
