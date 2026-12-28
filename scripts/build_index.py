"""Collect every skills/<name>/SKILL.md into skills.json, for the README table and a website.

Each entry: name, description, path, and the list of extra files the skill ships.
Run: python3 scripts/build_index.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def parse_frontmatter(text: str) -> dict:
    m = FRONTMATTER.match(text)
    if not m:
        raise ValueError("SKILL.md has no frontmatter")
    fields = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip().strip('"')
    return fields


def main() -> None:
    skills = []
    for skill_md in sorted((ROOT / "skills").glob("*/SKILL.md")):
        folder = skill_md.parent
        meta = parse_frontmatter(skill_md.read_text())
        if meta.get("name") != folder.name:
            raise SystemExit(f"{folder.name}: frontmatter name must match the folder name")
        files = sorted(str(p.relative_to(folder)) for p in folder.rglob("*") if p.is_file() and p.name != "SKILL.md")
        skills.append({
            "name": meta["name"],
            "description": meta.get("description", ""),
            "path": f"skills/{folder.name}",
            "files": files,
        })
    (ROOT / "skills.json").write_text(json.dumps({"skills": skills}, indent=2) + "\n")

    # Keep the README table in step with the skills.
    readme = ROOT / "README.md"
    rows = "\n".join(f"| [`{s['name']}`]({s['path']}) | {s['description']} |" for s in skills)
    table = f"<!-- skills:start -->\n| Skill | What it does |\n| --- | --- |\n{rows}\n<!-- skills:end -->"
    text = readme.read_text()
    text = re.sub(r"<!-- skills:start -->.*?<!-- skills:end -->", table, text, flags=re.S)
    readme.write_text(text)
    print(f"indexed {len(skills)} skill(s)")


if __name__ == "__main__":
    main()
