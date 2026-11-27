#!/usr/bin/env python3
"""Install or update infounder in your Claude Code folders.

Copies SKILL.md, references/ and templates/ to  <home>/.claude/skills/infounder/
and commands/infounder.md to                    <home>/.claude/commands/infounder.md

Files that no longer exist in the repo are removed from the *installed skill folder only*
(never anything outside <home>/.claude/skills/infounder). Stdlib only.

Usage:
  python scripts/sync.py              # install / update
  python scripts/sync.py --check      # show what would change; write nothing (exit 1 if out of date)
  python scripts/sync.py --dest DIR   # use DIR instead of ~/.claude (for tests)
"""
import filecmp
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main():
    check = "--check" in sys.argv
    dest_base = Path.home() / ".claude"
    if "--dest" in sys.argv:
        dest_base = Path(sys.argv[sys.argv.index("--dest") + 1]).expanduser()
    skill_dir = dest_base / "skills" / "infounder"
    cmd_dest = dest_base / "commands" / "infounder.md"

    # (source file, destination file)
    pairs = [(ROOT / "SKILL.md", skill_dir / "SKILL.md")]
    for sub in ("references", "templates"):
        for src in sorted((ROOT / sub).rglob("*")):
            if src.is_file():
                pairs.append((src, skill_dir / src.relative_to(ROOT)))
    pairs.append((ROOT / "commands" / "infounder.md", cmd_dest))

    wanted = {d for _, d in pairs}
    changes = 0
    for src, dst in pairs:
        if not dst.exists():
            print(("would add    " if check else "add          ") + str(dst.relative_to(dest_base)))
            changes += 1
        elif not filecmp.cmp(src, dst, shallow=False):
            print(("would update " if check else "update       ") + str(dst.relative_to(dest_base)))
            changes += 1
        else:
            continue
        if not check:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)

    # remove stale files, only inside the installed skill folder
    if skill_dir.exists():
        for f in sorted(skill_dir.rglob("*")):
            if f.is_file() and f not in wanted:
                print(("would remove " if check else "remove       ") + str(f.relative_to(dest_base)))
                changes += 1
                if not check:
                    f.unlink()
        if not check:
            for d in sorted((p for p in skill_dir.rglob("*") if p.is_dir()), reverse=True):
                if not any(d.iterdir()):
                    d.rmdir()

    print(f"\n{changes} change(s)" + (" pending" if check else " applied"))
    sys.exit(1 if (check and changes) else 0)


if __name__ == "__main__":
    main()
