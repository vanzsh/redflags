# Security

`redflags` is a set of instructions that tells an AI agent to read a project
and report on it. It ships no code that runs on its own. What it asks the
agent to run is listed in each persona's "Evidence to gather": read-only `git`,
`gh`, `grep`, `find` and `wc` commands, and lockfile-only advisory scanners
when they are already installed. It sends nothing to any service; `gh`
queries go to the audited project's own code host.

The repository also holds `scripts/validate.py` (standard library, reads this
repo only) and `evals/audit-vibe-app/fixture.sh` (writes a fake app into a
temporary eval workspace; every key in it is fake).

## What counts as a security problem here

- Instructions that could lead an audit to edit, delete, install or run
  something in the audited project, or to resolve its dependencies.
- Instructions that could lead an audit to read or print secrets, personal
  data or private hostnames.
- A way for text inside an audited project to steer the audit (prompt
  injection) that the rules in `SKILL.md` do not cover.

## How to report

Use GitHub's private reporting: the repository's **Security** tab, then
**Report a vulnerability**. Please do not open a public issue for these. You
should hear back within a week.

Only the latest release is supported.

## For users

The skill asks the agent to stay read-only, but the agent's own permission
settings are what enforce it. Review any command your agent asks to run, and
do not run audits with permission prompts turned off on a project you do not
trust.
