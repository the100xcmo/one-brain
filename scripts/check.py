#!/usr/bin/env python3
"""Weekly check for a one-brain folder. Reads files only; never changes them.

  python3 scripts/check.py                 check ./brain
  python3 scripts/check.py example/brain   check another folder
  --today YYYY-MM-DD                       pretend it is this date
  --strict                                 exit with an error if anything needs attention
"""
import argparse
import re
import sys
from datetime import date
from pathlib import Path

CORE = ["facts.md", "voice.md", "claims.md", "approvals.md"]
MAX_INBOX_DAYS = 14
MAX_PROJECT_DAYS = 30
MAX_CORE_WORDS = 4000
BLANK = re.compile(r"\[[^\]\n]+\](?!\()")
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


def header(text):
    """Return the key: value lines between the --- marks at the top of a file."""
    match = re.match(r"---\r?\n(.*?)\r?\n---", text, re.S)
    if not match:
        return {}
    pairs = (line.split(":", 1) for line in match[1].splitlines() if ":" in line)
    return {key.strip(): value.strip() for key, value in pairs}


def to_date(value):
    try:
        return date.fromisoformat((value or "").strip())
    except ValueError:
        return None


def days(count):
    return "1 day" if count == 1 else f"{count} days"


def notes_in(folder):
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.glob("*.md") if not p.name.startswith("_"))


def check_core(brain, today):
    words = 0
    for name in CORE:
        path = brain / name
        if not path.exists():
            yield f"{name}: missing."
            continue
        text = path.read_text(encoding="utf-8")
        words += len(text.split())
        blanks = len(BLANK.findall(text))
        if blanks:
            yield f"{name}: {blanks} blank{'' if blanks == 1 else 's'} to fill in."
        info = header(text)
        reviewed = to_date(info.get("reviewed"))
        every = info.get("review_every_days", "")
        if reviewed is None:
            if not blanks:
                yield f"{name}: no valid review date. Add 'reviewed: YYYY-MM-DD'."
        elif every.isdigit() and (today - reviewed).days > int(every):
            late = (today - reviewed).days - int(every)
            yield f"{name}: review is {days(late)} overdue."
    if words > MAX_CORE_WORDS:
        yield f"Core files: {words:,} words. Aim for under {MAX_CORE_WORDS:,} so people read them."


def check_claims(brain, today):
    path = brain / "claims.md"
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|") or len(cells) < 4:
            continue
        if cells[0] == "Claim" or set(line) <= set("|-: "):
            continue
        missing = [n for n, c in zip(["source", "date", "approver"], cells[1:4]) if not c]
        if missing:
            yield f'claims.md: "{cells[0]}" has no {" or ".join(missing)}.'


def check_inbox(brain, today):
    path = brain / "inbox.md"
    if not path.exists():
        yield "inbox.md: missing."
        return
    old, undated = [], 0
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("- "):
            continue
        found = DATE.search(line[:14])
        when = to_date(found[0]) if found else None
        if when is None:
            undated += 1
        elif (today - when).days > MAX_INBOX_DAYS:
            old.append((today - when).days)
    if old:
        noun = "note is" if len(old) == 1 else "notes are"
        yield f"inbox.md: {len(old)} {noun} over {MAX_INBOX_DAYS} days old. The oldest is {days(max(old))}."
    if undated:
        yield f"inbox.md: {undated} note{'' if undated == 1 else 's'} without a valid date."


def check_decisions(brain, today):
    files = {p.name: header(p.read_text(encoding="utf-8")) for p in notes_in(brain / "decisions")}
    for name, info in files.items():
        where = f"decisions/{name}"
        status, old, new = (info.get(k, "") for k in ("status", "replaces", "replaced_by"))
        if status not in ("current", "replaced"):
            yield f"{where}: status should be 'current' or 'replaced'."
        if not info.get("owner"):
            yield f"{where}: no owner."
        if to_date(info.get("date")) is None:
            yield f"{where}: no valid date."
        if status == "replaced" and not new:
            yield f"{where}: marked as replaced, but doesn't say by what."
        if status == "current" and new:
            yield f"{where}: marked as current, but says it was replaced by {new}."
        if new and new not in files:
            yield f"{where}: replaced by {new}, which doesn't exist."
        if old.endswith(".md"):
            if old not in files:
                yield f"{where}: replaces {old}, which doesn't exist."
            elif files[old].get("status") == "current" and not files[old].get("replaced_by"):
                yield f"decisions/{old}: still marked as current, but {name} replaces it."


def check_projects(brain, today):
    for path in notes_in(brain / "projects"):
        info = header(path.read_text(encoding="utf-8"))
        if info.get("status") != "active":
            continue
        updated = to_date(info.get("updated"))
        if updated is None:
            yield f"projects/{path.name}: no valid 'updated' date."
        elif (today - updated).days > MAX_PROJECT_DAYS:
            yield f"projects/{path.name}: active, but not updated for {days((today - updated).days)}."


def main():
    parser = argparse.ArgumentParser(description="Weekly check for a one-brain folder.")
    parser.add_argument("brain", nargs="?", default=str(Path(__file__).resolve().parent.parent / "brain"))
    parser.add_argument("--today", type=date.fromisoformat, default=date.today())
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()
    brain = Path(args.brain)
    if not brain.is_dir():
        sys.exit(f"Can't find the folder {brain}.")
    checks = (check_core, check_claims, check_inbox, check_decisions, check_projects)
    found = [problem for check in checks for problem in check(brain, args.today)]
    if not found:
        print("All clear. Nothing needs attention this week.")
        return
    print(f"{len(found)} thing{'' if len(found) == 1 else 's'} to look at:\n")
    for problem in found:
        print(f"- {problem}")
    if args.strict:
        sys.exit(1)


if __name__ == "__main__":
    main()
