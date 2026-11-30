# Release checks

The public package version is `v0.1.0-beta.1`. The editorial workflow has its own version, `3`, recorded in each new Run.

Before publication on 2026-11-30, a clean project install using `skills@1.7.2` produced byte-identical copies of the seven installable files for Codex and Claude Code. Both restore tests passed. The workflow model and effort settings, documentation links and the README title image at 360 pixels wide were also checked.

## Reproduce the distribution checks

1. From the repository root, run `python3 -m unittest discover -s tests` with Python 3.9 or later. The tests use a new library path, two different clips named `shot.mov`, a repeated restore, and a missing clip. On a missing clip, the project documents must keep their original bytes.
2. Run `python3 scripts/package.py` from the checked-out release. This packages the **committed** files under `skills/film-flow/` and writes `dist/film-flow.zip`, `dist/film-flow.skill` and `dist/package-manifest.json`. Both downloads contain the same bytes. Check the downloaded archive with `shasum -a 256 film-flow.zip` against the manifest's `archives` entry.
3. In an empty directory, use the tagged install command from the [README](../README.md) without `--global`. With `--copy`, compare the installed files under `.agents/skills/film-flow/` and `.claude/skills/film-flow/` against the tagged skill directory.

## Editorial verification

The [four scenarios](../evals/evals.json) describe expected behavior, including the return to Astra, a film without dialogue and transfer to an offline Mac. To assess one, run it in Orca and retain the actual model and effort, accepted timeline revision, timecoded evidence and Sol's delivery review.

The distribution checks exercise installation, archive contents and path restoration. A new four-role Orca edit and native CapCut playback on a second Mac were not run for this release. Verify both for the actual project before claiming that its handoff succeeded.
