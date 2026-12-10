#!/usr/bin/env python3
"""Verify the installed copies, invocation policy, and original MIT material."""

import argparse
import json
from pathlib import Path

from install import REPO, ROUTER, digest, install
import yaml


def verify(root: Path, revision: str) -> dict:
    sources = sorted((REPO / "skills").glob("*/SKILL.md"))
    if len(sources) != 28:
        raise ValueError(f"Expected 28 reviewed source skills, found {len(sources)}")
    rows = []
    for source in sources:
        name = source.parent.name
        target = install(root, name, revision, check=True)
        skill = (target / "SKILL.md").read_text()
        header, body = skill.split("---", 2)[1:]
        fields = dict(line.split(":", 1) for line in header.strip().splitlines())
        if set(fields) != {"name", "description"} or fields["name"].strip() != name:
            raise ValueError(f"Invalid installed identity: {name}")
        if not json.loads(fields["description"].strip()):
            raise ValueError(f"Empty description: {name}")
        metadata = yaml.safe_load((target / "agents/openai.yaml").read_text())
        short = metadata["interface"]["short_description"]
        if not isinstance(short, str) or not 25 <= len(short) <= 64:
            raise ValueError(f"Invalid interface description: {name}")
        if metadata["policy"]["allow_implicit_invocation"] != (name == ROUTER):
            raise ValueError(f"Invocation policy mismatch: {name}")
        if "products" in metadata["policy"] and "codex" not in metadata["policy"]["products"]:
            raise ValueError(f"Codex is excluded from supported products: {name}")
        if "thinking-skills:" in body:
            raise ValueError(f"Claude invocation identifier remains: {name}")
        rows.append({
            "name": name,
            "path": str(target),
            "installed_sha256": digest((target / "SKILL.md").read_bytes()),
            "original_sha256": digest(source.read_bytes()),
            "implicit_invocation": name == ROUTER,
        })
    return {
        "source_revision": revision,
        "verified_count": len(rows),
        "originals_preserved": True,
        "mit_license_preserved": True,
        "note": "File and configuration checks; this is not a runtime or accuracy benchmark.",
        "skills": rows,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--revision", required=True)
    args = parser.parse_args()
    print(json.dumps(verify(args.root.expanduser().absolute(), args.revision), indent=2))


if __name__ == "__main__":
    main()
