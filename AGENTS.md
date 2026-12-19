# Working on this repo

This repo is the `redflags` agent skill: Markdown instructions, not an app.

- Check every change with `python3 scripts/validate.py`.
- The skill lives in `skills/redflags/`. Personas follow
  `skills/redflags/references/persona-format.md`; every evidence command must
  be read-only and portable (`[[:space:]]`, not `\s`, in `git grep -E`).
- A new persona needs a line in the `SKILL.md` "Bundled" list and a row in
  the README panel table.
- Description or trigger changes: run `claude plugin eval . --tag trigger`.
  Workflow, persona or report-format changes: run
  `claude plugin eval . --tag audit --scaffold --allow-tools Bash`.
- Add a line under `## [Unreleased]` in `CHANGELOG.md`. Never bump the
  version or tag outside a release.
- Keep everything generic: no project, company or person names.
