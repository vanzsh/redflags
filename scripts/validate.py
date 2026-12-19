#!/usr/bin/env python3
"""Check that the skill, its personas, the eval cases and the plugin manifests agree.

Usage: python3 scripts/validate.py [--tag vX.Y.Z]   (standard library only; run from anywhere)
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "redflags"
SECTIONS = ["Who you are", "What you look at", "Evidence to gather", "Usual red flags", "Out of scope"]
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


def frontmatter(path):
    """Top-level `key: value` pairs; a folded value (`>-`) is joined from its indented lines."""
    match = re.match(r"---\n(.*?)\n---\n", path.read_text(), re.S)
    check(match, f"{path.relative_to(ROOT)}: no frontmatter")
    fields, key = {}, None
    for line in (match.group(1).splitlines() if match else []):
        if line[:1].isspace() and key:
            fields[key] = (fields[key] + " " + line.strip()).strip()
        elif ":" in line:
            key, value = line.split(":", 1)
            fields[key] = re.sub(r"\s+#.*$", "", value).strip().lstrip(">-").strip()
    return fields


skill_md = SKILL / "SKILL.md"
skill = frontmatter(skill_md)
body = skill_md.read_text()
check(skill.get("name") == SKILL.name, "SKILL.md: name must equal its folder name")
check(0 < len(skill.get("description", "")) <= 1024, "SKILL.md: description must be 1 to 1024 characters")
check(set(skill) <= {"name", "description", "license", "compatibility", "metadata", "allowed-tools"},
      "SKILL.md: frontmatter has keys outside the Agent Skills spec")
check(body.count("\n") <= 500, "SKILL.md: keep it under 500 lines")
for ref in set(re.findall(r"`((?:references|personas)/[\w.-]+\.md)`", body)):
    check((SKILL / ref).is_file(), f"SKILL.md names a missing file: {ref}")

readme = (ROOT / "README.md").read_text()
ids = {}
personas = sorted((SKILL / "personas").glob("*.md"))
check(len(personas) >= 3, "personas/: the default run needs at least three personas")
for path in personas:
    rel, text, meta = path.relative_to(ROOT), path.read_text(), frontmatter(path)
    for key in ("name", "title", "id", "fits"):
        check(meta.get(key), f"{rel}: frontmatter is missing `{key}`")
    check(meta.get("name") == path.stem, f"{rel}: `name` must equal the file name")
    check(re.fullmatch(r"[A-Z]{1,2}", meta.get("id", "")), f"{rel}: `id` must be one or two capital letters")
    check(meta.get("id") not in ids, f"{rel}: id {meta.get('id')} is already used by {ids.get(meta.get('id'))}")
    ids[meta.get("id")] = path.name
    check(re.findall(r"^## (.+)$", text, re.M) == SECTIONS, f"{rel}: sections must be exactly {SECTIONS}, in that order")
    check(text.count("\n") <= 120, f"{rel}: keep a persona under 120 lines")
    check(f"`{path.stem}`" in body, f"SKILL.md does not list the bundled persona `{path.stem}`")
    check(f"| {meta.get('id')} |" in readme, f"README.md persona table has no row for id {meta.get('id')}")

plugin = json.loads((ROOT / ".claude-plugin" / "plugin.json").read_text())
market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
check(plugin["name"] == SKILL.name, "plugin.json: name must equal the skill name")
check(any(p["name"] == plugin["name"] for p in market["plugins"]), "marketplace.json does not list the plugin")
check(all("version" not in p for p in market["plugins"]), "marketplace.json: set the version in plugin.json only")
released = re.search(r"^## \[(\d+\.\d+\.\d+)\]", (ROOT / "CHANGELOG.md").read_text(), re.M)
check(released and released.group(1) == plugin["version"],
      "plugin.json version must equal the newest released version in CHANGELOG.md")
check((SKILL / "LICENSE").read_text() == (ROOT / "LICENSE").read_text(), "skill LICENSE differs from the root LICENSE")
if "--tag" in sys.argv:
    tag = sys.argv[sys.argv.index("--tag") + 1]
    check(tag == f"v{plugin['version']}", f"tag {tag} does not match plugin.json version {plugin['version']}")

kinds = {"min: 1" in p.read_text() for p in (ROOT / "evals" / "triggers").glob("*/case.yaml")}
check(kinds == {True, False}, "evals/triggers/ needs cases that should and should not trigger")

for message in errors:
    print("FAIL", message)
print(f"{len(personas)} personas, version {plugin['version']}: " + ("ok" if not errors else f"{len(errors)} problem(s)"))
sys.exit(1 if errors else 0)
