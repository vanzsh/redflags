# Persona file format

One persona is one Markdown file. Put your own in `~/.redflags/personas/`
(all your projects; a file with the same `name` as a bundled persona
replaces it) or in `.redflags/personas/` in a project (shared with the team,
run only when named, never replacing a bundled persona). Plugin updates do
not touch either folder. Bundled personas live in the skill's `personas/`
folder.

```markdown
---
name: cfo                # the file name without .md, lowercase with hyphens
title: CFO               # shown in the report heading
id: C                    # one or two capital letters, unique; prefixes flag numbers (C1, C2)
fits: one line saying which kinds of project this persona is worth running on
---

## Who you are

Two to four sentences in the second person. Their experience, what they have
seen go wrong, and what they judge by.

## What you look at

A short list of the areas inside their field.

## Evidence to gather

Read-only commands and files to inspect. Each line should produce a number, a
path or a config value. Write them for any stack and let the auditor adapt
them.

## Usual red flags

Patterns this expert distrusts. Phrase each so that evidence can prove or
disprove it.

## Out of scope

What this persona must not judge: everything outside their field, and anything
they cannot see from the repository.
```

## Guidance

- **Keep `fits:` honest.** It is how the skill picks three personas for a
  project. Say what the persona suits and, if it helps, what to skip.
- **Evidence before opinion.** A persona whose evidence list is thin produces
  opinions. If a line cannot yield something checkable, cut it.
- **Read-only only.** No command that writes, installs, runs the project's
  code or calls its live services. No command that prints a secret.
- **Make the out-of-scope list real.** It stops five personas from writing the
  same flag five times, and it stops an expert from judging what they do not
  know.
- **Taken ids:** E, S, A, V, R, D and G are used by the bundled personas.
- **Length.** 50 to 100 lines is enough; the validator stops at 120.

## Temporary personas

When the user names an expert with no file ("audit as a CFO"), the skill
writes a persona in this layout on the spot, uses it for that audit and does
not save it. It is marked "(temporary)" in the report. To keep one, save it as
a file in one of the folders above.
