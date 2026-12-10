# Codex installation

This additive adapter leaves all 28 source skills and the MIT license unchanged.
The router's display name is **Raciocínio lógico avançado**; its stable technical
identifier remains `thinking-model-router` so existing routes keep working.
Its purpose is to preserve the catalog's selective loading and avoid spending
tokens on 27 irrelevant procedures. It makes no measured accuracy or cost claim.

Requirements: Codex with Agent Skills support; Python 3.10+; a reviewed clone of
this repository. PyYAML is needed by `verify.py` and to check metadata normalized
by the host. Git is required for source provenance and saving personal skills.
Node.js is only needed for the existing source validation gates. No npm package,
MCP server, API key, or provider switch is required by the skills themselves.

Review `skills/*/SKILL.md`, `LICENSE`, and `codex/install.py` before installing.
Record the full source commit with `git rev-parse HEAD`. For each skill, run:

```bash
python3 codex/install.py --root /absolute/personal-skills-root \
  --skill thinking-model-router --revision FULL_REVIEWED_COMMIT_SHA
```

In ChatGPT Work, use the personal-skills checkout and save each skill separately
with the host's skill-management workflow. For standalone Codex, the same adapter
can target a project's `.agents/skills` directory. Do not install duplicate copies
in overlapping discovery paths. Re-running the command is read-only when all
managed files match; YAML formatting and host-added icons/product lists are
compared semantically. Differing or disabled installations require explicit review.
Use `--check` to verify an installation, including after directory reconciliation.
Verify all 28 installed bundles together:

```bash
python3 codex/verify.py --root /absolute/personal-skills-root \
  --revision FULL_REVIEWED_COMMIT_SHA
```

Each installation contains:

- `SKILL.md`: Codex metadata and the original procedure; the router's invocation
  paragraph resolves exact Codex names instead of Claude plugin IDs.
- `agents/openai.yaml`: display metadata and Codex invocation policy. The router
  is eligible for implicit invocation; the other 27 are explicitly selected.
- `references/original.md`: byte-for-byte original source, retained for audit.
- `LICENSE`: byte-for-byte MIT license.
- `provenance.json`: source revision and SHA-256 digests.

The original `disable-model-invocation: true` is translated into Codex's policy,
rather than left as an unsupported frontmatter field. Allowing the router is a
user preference, not a change to the upstream performance-evidence verdict.
Append `codex/router-instructions.md` once to Codex's user `AGENTS.md` to make that
preference explicit across projects. Preserve any existing instructions. For
project-scoped use, append it to that project's `AGENTS.md` instead.

Validate the actual installed directories with the host validator and Codex's
`skills/list` API using `forceReload: true` when the native runtime is available.
Check all 28 exact names, enabled
status, unique paths, and absence of errors. Exercise the router with routine,
diagnosis, risk, and decision prompts, including a negative NONE case. A small
smoke test verifies loading and basic behavior, not improved reasoning accuracy.

The optional upstream LLM evaluation harness uses the authenticated `droid` CLI.
It is not required for installation; existing historical results do not certify
this Codex adapter. Refresh the Skills page or open a new conversation if the
current conversation retains an older catalog.
