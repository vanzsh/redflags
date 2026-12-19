# Changelog

All notable changes are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/); see CONTRIBUTING.md for what
counts as breaking.

## [Unreleased]

## [0.1.0] - 2026-12-19

### Added

- The `redflags` skill: a read-only, whole-repo audit by a panel of outside
  experts, each run alone (as a subagent where the agent supports it), with a
  fixed numbered report and a "Fix first" list.
- Seven personas: staff engineer, security engineer, AI engineer, vibe
  coding coach, reliability engineer, product designer, growth/SEO lead.
- Any expert the user names ("as a CFO") as a temporary persona; user personas
  in `.redflags/personas/` and `~/.redflags/personas/`.
- Fix requests by item ("fix 2", "fix the highs", "fix all"), each re-checked.
- Claude Code plugin and marketplace manifests; skills CLI support for Codex,
  Cursor, Gemini CLI, GitHub Copilot and others.
- `claude plugin eval` suites: 25 trigger cases (25/25 pass), and a fixture
  app with 13 planted problems and 3 traps, scored with and without the
  skill (1.00 with, 0.61 without; two runs each, Claude Code 2.1.346).
- `scripts/validate.py`, CI, a tag-driven release workflow, Dependabot for
  actions, issue and pull request templates.
