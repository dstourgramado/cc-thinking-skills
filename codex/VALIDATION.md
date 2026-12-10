# Codex installation validation — 2026-12-10

Reviewed source revision: `7b8fece345dfaa11773be7152ccd194589cb5437`.
All 28 source `SKILL.md` files, the source `AGENTS.md`, and `LICENSE` were
preserved. The integration adds files only under `codex/`.

## Prerequisites and review

Detected: Codex CLI `0.172.0-alpha.2`, Python `3.12.16`, Git `2.56.1`,
Node.js `24.22.3`, and PyYAML. No additional package or API key was installed.
The 28 skill bundles contain Markdown procedures, without bundled executable
scripts or network dependencies. All procedures and the router were reviewed
before installation. Source validation scripts were inspected before execution.

The original catalog is manual-only. The additive adapter translates that policy
into Codex metadata: the router can be invoked implicitly by user preference;
the other 27 remain explicitly selected. Only the router's Claude-specific
invocation paragraph changes in the installed procedure. Every installed skill
retains the exact original in `references/original.md`, the exact MIT `LICENSE`,
and a source-revision/SHA-256 provenance record. Host-generated display assets
and YAML formatting are preserved during semantic metadata verification.

## Checks performed

| Check | Result |
| --- | --- |
| `node scripts/validate-skills.js` | 28/28 pass |
| `EVAL_RUN=dstour-codex-install node evals/run-structural.js` | 100%; no failed skills |
| Host `quick_validate.py` on each actual installed directory | 28/28 pass |
| `codex/verify.py` on the actual installed directories | 28/28 pass |
| Source files and installed preserved originals | All 28 byte-for-byte equal |
| MIT license in source and each installed bundle | Byte-for-byte equal |
| Skill names and supported Codex product policy | 28 unique names; no missing skill |
| Invocation configuration | Router implicit; 27 leaf skills explicit |
| Adapter guards | Invalid names/unpinned revision rejected; changed policy rejected |
| Host-normalized YAML | Accepted without weakening managed field checks |
| Python syntax and whitespace checks | Pass |

The router preference was installed in the current Work workspace's `AGENTS.md`.
The user-level instruction directory is read-only, so no global instruction file
was overwritten. The personal skill installations were saved individually.

## Practical checks

Three independent agent runs used the actual installed files, resolved by exact
frontmatter name after installation changed the directory names:

| Task | Observed result |
| --- | --- |
| Correct one spelling error | `NONE`; directly corrected the sentence |
| Investigate HTTP 500 with three unconfirmed timeout causes | One primary: `thinking-scientific-method`; discriminating observations without invented cause |
| Review a transfer campaign before spending R$ 5,000 | One primary: `thinking-pre-mortem`; concrete failure paths, owners, and release gates |

The positive runs also read the selected installed leaf procedure. These are
small functional smoke checks, not a measured accuracy or cost benchmark.

## Runtime limits

Native `codex app-server` / `skills/list` and `codex debug prompt-input` probes
could not finish because the CLI attempted to write into a read-only application
home. Redirecting the SQLite state and log locations did not fully resolve that
restriction. Native end-to-end CLI execution is therefore **not certified** by
this validation. The file checks and practical agent checks above did finish.

The optional upstream `droid` evaluation CLI was not available. No upstream live
LLM benchmark or performance-ablation study was run. Historical repository
results are not presented as evidence for this installation.

## Reproduce installed-file verification

Use the same reviewed source revision and the actual personal-skills root:

```bash
python3 codex/verify.py --root /absolute/personal-skills-root \
  --revision 7b8fece345dfaa11773be7152ccd194589cb5437
```

The command resolves reconciled directories by exact skill name, checks the
adapter's managed metadata fields, and verifies every original/license byte.
The GitHub integration files do not contain machine-specific installation IDs,
credentials, transient CLI logs, or benchmark output directories.
