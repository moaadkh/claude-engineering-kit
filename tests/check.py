"""Offline structure checks for this repository. No project code is executed."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parents[1]
lessons = root / "lessons"
skill = root / ".claude/skills/engineering-review/SKILL.md"


def require(condition, message):
    if not condition:
        sys.exit(message)


def read(path):
    require(path.resolve().is_relative_to(root), f"Outside repository: {path}")
    return path.read_text(encoding="utf-8")


workflow = read(root / "CLAUDE.md")
require("lessons/" in workflow and "recurs" in workflow, "Missing recursive discovery")
require("Use when:" in workflow and "Read each trusted lesson in full" not in workflow,
        "Expected selective lesson discovery")
files = sorted(lessons.rglob("*.md"))
require(files, "No lessons found")
for path in files:
    require(path.resolve().is_relative_to(lessons), f"Outside lessons: {path}")
    lines = read(path).splitlines()
    header = lines[:3]
    require(header and re.fullmatch(r"# \S.*", header[0]), f"Missing lesson title: {path}")
    first = next((line for line in header[1:] if line.strip()), "")
    # Only the checker looks past line 3 for an adjacent duplicate.
    end = 3 if len(header) > 1 and header[1].strip() else 4
    count = sum(line.lstrip().startswith("Use when:") for line in lines[1:end])
    require(count == 1 and re.fullmatch(r"Use when: \S.*", first),
            f"Expected one Use when: line after the title (optional blank line): {path}")
    require(path.name not in workflow, f"Hardcoded lesson: {path.name}")

parts = read(skill).split("---\n", 2)
require(len(parts) == 3 and not parts[0], "Missing skill frontmatter")
for field in ("name: engineering-review", "disable-model-invocation: true"):
    require(field in parts[1].splitlines(), f"Missing {field}")
# The shipped manual review uses a flat, single-line metadata subset.
# Expanding this set requires an explicit review of the kit's contract.
seen = set()
for line in parts[1].splitlines():
    if not line.strip() or line.startswith("#"):
        continue
    field = re.fullmatch(r"([a-z-]+): \S.*", line)
    require(field, "Expected flat review metadata")
    key = field[1]
    require(key in {"name", "description", "argument-hint", "disable-model-invocation"},
            f"Unexpected review metadata: {key}")
    require(key not in seen, f"Duplicate review metadata: {key}")
    seen.add(key)
require("description" in seen, "Missing description")
require("$ARGUMENTS" in parts[2], "Missing review input")

for path in [root / "README.md", root / "CONTRIBUTING.md", root / "CLAUDE.md",
             skill, *files, *(root / "docs").rglob("*.md")]:
    for target in re.findall(r"\]\(([^)]+)\)", read(path)):
        if target.startswith(("https://", "#")):
            continue
        dest = (path.parent / target.split("#")[0]).resolve()
        require(dest.is_relative_to(root) and dest.exists(), f"Bad link in {path}: {target}")

print(f"PASS: {len(files)} lessons, workflow, review skill and local Markdown links")
