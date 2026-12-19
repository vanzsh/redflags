# Report format

The layout is fixed so the user can answer by number. Keep the headings, the
order and the table columns exactly as below, and add nothing else: the
"Answer with fix" line is the last line of the report. No intro
above the title, no notes between sections, no per-persona "Fixes" or "Not
checked" lists (those are the personas' working notes).

```markdown
# Red flags: <project name>

Audited <the whole repo | folder> at commit `<short sha>` (<clean | N uncommitted changes>) on <YYYY-MM-DD> as <Persona A>, <Persona B> and <Persona C>.

Why these three: <A: reason>. <B: reason>. <C: reason>.

## <Persona A title>

| # | Red flag | Evidence | Why it matters | Severity |
|---|----------|----------|----------------|----------|
| E1 | <the problem, as a fact> | measured: `<command>` → <output> | <what goes wrong, for whom> | high |
| E2 | <the problem, as a fact> | inferred: `<path>:<line>` <what it shows> | <what goes wrong, for whom> | medium |

Leave alone:
- <what works and should not be touched, with its path or number>
- <a second one>

## <Persona B title>

(same table, same "Leave alone" list)

## Fix first

1. **<What to fix>** (E1, S3). <Smallest fix, one sentence.> Effort: <minutes | hours | days>.
2. ...
3. ...
4. ...
5. ...

## Not checked

- <what the audit could not see or did not run, and why>
- Personas not run: <names>.
- Dropped on re-check: <N flags, with the reason in a few words | none>.

Answer with "fix" and an item number or flag id, such as "fix 2", to act on it. Nothing has been changed.
```

## Rules for filling it in

**Opening line.** One sentence: what, which commit, which personas. Name the
scope as "the whole repo" or a folder relative to the repo root, never as an
absolute path: it is long and can show a user name. The "Why these" line
appears only when the skill chose the personas; drop it when the user named
them. Mark a temporary persona "(temporary)".

**Flag numbers.** Each persona's `id` letter plus a count from 1: `E1`, `E2`,
`S1`. Numbers stay stable for the rest of the conversation. If you drop a flag
on re-check, renumber before you show the report, so there are no gaps.

**Tables.** At most 10 rows per persona, worst first: all high, then medium,
then low. A flag that two personas both found stays in both tables: two
independent finds are stronger than one. If a persona found nothing, write "No red flags found in this field."
and still give its "Leave alone" list.

**Evidence cell.** Starts with `measured:` or `inferred:`. Then one of:

- a number and the command that produced it: `git ls-files | wc -l` → 212
- a path with a line: `src/auth.js:41`
- a command and its output

Put commands and paths in backticks so they can be copied. Shorten long output
to the part that proves the flag. Write `|` inside a cell as `\|`. Keep every
cell under 30 words; if a persona handed back a longer one, cut it to the one
fact that proves the flag. Never put a secret, personal data or a
private hostname here: give the path and line and name the kind of value
("a live API key").

**Why it matters.** The consequence for this project in one sentence: who is
hurt and how. For a disputed practice, add "Disputed:" and both sides in one
line. A disputed practice that produced no flag is left out.

**Severity.** `high`, `medium` or `low`, as defined in `persona-brief.md`.

**Leave alone.** Two or three lines per persona. Things that work and that a
well-meaning cleanup would damage. Each needs a path or a number. This is not
a place for compliments.

**Fix first.** Exactly five items across all personas, or fewer if the audit
found fewer than five flags. Order them by risk removed per unit of effort: a
high flag fixed in minutes comes before a high flag fixed in days. Each item
names the flags it closes and the one smallest change that closes them, not a
choice of two. When two personas flagged the same thing, it is one item that
cites both numbers.

**Not checked.** Merge the personas' lists and remove repeats. Start each line
with the thing that was not checked. Always say that tests were not run,
whether CI and pull request data were reachable, which personas were not run,
and, when there were no subagents, that the personas ran in one context and
were not independent.

**Language.** Plain, short English. No praise, no "overall the project is in
good shape", no "might", "could potentially" or "consider". If something is
uncertain, the flag is `inferred` and says why. No summary paragraph after the
last line.
