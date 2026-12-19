# Contributing

Issues and pull requests are welcome. The skill is plain Markdown, so most
changes are edits to one file.

## Layout

| Path | What it is |
|------|------------|
| `skills/redflags/SKILL.md` | The workflow and rules. Keep it short. |
| `skills/redflags/personas/` | One expert per file. |
| `skills/redflags/references/` | The persona method, the report layout, the persona file format. |
| `.claude-plugin/` | Plugin and marketplace manifests for Claude Code. |
| `evals/triggers/` | Prompts that should and should not load the skill. |
| `evals/audit-vibe-app/` | A fixture app with planted problems, and the graders that score an audit of it. |
| `examples/` | Real reports from the fixture. |
| `scripts/validate.py` | The consistency check that CI runs. |

## Add or change a persona

1. Copy the layout in
   [persona-format.md](skills/redflags/references/persona-format.md) into a
   new file in `skills/redflags/personas/`.
2. Give it an unused `id` and an honest `fits:` line.
3. Use read-only commands only in "Evidence to gather": nothing that writes,
   installs, resolves dependencies, runs the project's code, calls its live
   services or prints a secret. Test each command on a real repo, on macOS
   and Linux (`git grep -E` has no `\s`; use `[[:space:]]`).
4. Add its name to the "Bundled" list in `SKILL.md` and its row to the panel
   table in `README.md`. `validate.py` fails until both are there.

## Before you open a pull request

```sh
python3 scripts/validate.py                                       # always
claude plugin validate .                                          # manifests
claude plugin eval . --tag trigger -j 8                           # description changed (~$2)
claude plugin eval . --tag audit --scaffold --allow-tools Bash    # workflow, persona or format changed (~$5-15)
```

The eval runs use your own Claude credentials. `--scaffold` runs
`evals/audit-vibe-app/fixture.sh`, which only writes files and git commits in
a temporary workspace. Results land in `evals/results/` (git-ignored). Put the
audit score and cost in the pull request.

## Commit messages and versions

- Commit messages: a short imperative subject ("Add reliability engineer
  persona"), a blank line, then why if it is not obvious. No prefixes needed.
- Versions follow [Semantic Versioning](https://semver.org/) as it applies to
  a prompt:
  - **Major:** renaming the skill, removing a persona or a command users type,
    or a report-format change that breaks people who parse it.
  - **Minor:** a new persona, command or capability; triggering on more
    requests.
  - **Patch:** wording, fixes to evidence commands, docs.
  - While on `0.x`, breaking changes bump the minor version.
- Every change gets a line under `## [Unreleased]` in `CHANGELOG.md`.

## Releases (maintainers)

Plugin users update only when the version in `.claude-plugin/plugin.json`
changes. skills CLI users get whatever is on `main`. So `main` must always be
releasable: work on branches, merge through pull requests with CI green, and
release soon after anything users would notice.

1. Move the `Unreleased` entries under `## [X.Y.Z] - YYYY-MM-DD`. Put
   breaking changes first, under `### Changed (breaking)`, with what users
   must do.
2. Set the same version in `.claude-plugin/plugin.json`. Never set a version
   in `marketplace.json`, and never rename the plugin or skill: installs are
   keyed on the name.
3. Run both eval suites and note the scores in the CHANGELOG entry.
4. Commit "Release vX.Y.Z", push, wait for CI, then
   `git tag -a vX.Y.Z -m "redflags vX.Y.Z" && git push origin vX.Y.Z`. The
   release workflow checks the tag against `plugin.json` and `CHANGELOG.md` and
   publishes the GitHub Release from the CHANGELOG section.

Tags are protected: a published tag is never moved or deleted. A bad release
is fixed by a new patch release.

## Rules for content

- Keep everything generic: no project, company or person names.
- The skill stays read-only. A change that lets an audit edit, install or run
  project code will not be merged.
- Do not paste audit reports of other people's repositories into issues, pull
  requests or the repository. Reproduce the case in the fixture or a small
  public repo instead.
- Plain, short English.
