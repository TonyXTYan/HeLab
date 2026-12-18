"""Check that this repo is a valid HeLab lab pack (run by CI on Ubuntu; standard library only).

Checks:
1. requirements.txt pins the app as exactly one ``helab @ git+https://github.com/TonyXTYan/HeLabCore@<tag>``
   line, and the README names the same tag.
2. With ``--online``: that tag exists on GitHub (``git ls-remote``).
3. Every JSON file outside .ai/sessions, archive/, .vscode/ and the data folders parses.
4. Relative links in README.md, AGENTS.md and .ai/memory/MEMORY.md point at files that exist
   (links into the gitignored .ai/local/ are allowed: they live on Tony's Mac only).
5. The memory index and the folders the pack promises are there.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PIN = re.compile(r"^helab @ git\+https://github\.com/TonyXTYan/HeLabCore@(v\d+\.\d+\.\d+(?:(?:a|b|rc)\d+)?)$")
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
# .vscode holds JSON with comments (JSONC), which json can't read.
SKIP_JSON = ("tests_sample_data", "testdata", "legacy", ".ai/sessions", "archive", ".git", ".vscode")
REQUIRED = (".ai/memory/MEMORY.md", "AGENTS.md", "CLAUDE.md", "README.md", "requirements.txt")


def pinned_tag(errors: list[str]) -> str | None:
    lines = [line.strip() for line in (ROOT / "requirements.txt").read_text(encoding="utf-8").splitlines()
             if line.strip() and not line.lstrip().startswith("#")]
    pins = [m.group(1) for line in lines if (m := PIN.match(line))]
    if len(pins) != 1 or len(lines) != 1:
        errors.append(f"requirements.txt: want exactly one pinned HeLabCore line, found {lines}")
        return None
    if pins[0] not in (ROOT / "README.md").read_text(encoding="utf-8"):
        errors.append(f"README.md doesn't name the pinned tag {pins[0]}")
    return pins[0]


def tag_exists(tag: str, errors: list[str]) -> None:
    out = subprocess.run(["git", "ls-remote", "--tags", "https://github.com/TonyXTYan/HeLabCore",
                          f"refs/tags/{tag}"], capture_output=True, text=True, timeout=60)
    if out.returncode != 0 or not out.stdout.strip():
        errors.append(f"tag {tag} not found on TonyXTYan/HeLabCore ({out.stderr.strip() or 'no match'})")


def json_files(errors: list[str]) -> int:
    count = 0
    for path in ROOT.rglob("*.json"):
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(SKIP_JSON):
            continue
        count += 1
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (ValueError, UnicodeDecodeError) as exc:
            errors.append(f"{rel}: not valid JSON ({exc})")
    return count


def links(errors: list[str]) -> int:
    count = 0
    for name in ("README.md", "AGENTS.md", ".ai/memory/MEMORY.md"):
        page = ROOT / name
        for target in LINK.findall(page.read_text(encoding="utf-8")):
            if "://" in target or target.startswith("mailto:"):
                continue
            count += 1
            resolved = (page.parent / target).resolve()
            if (ROOT / ".ai" / "local") in resolved.parents:
                continue
            if not resolved.exists():
                errors.append(f"{name}: broken link {target}")
    return count


def main(argv: list[str]) -> int:
    errors: list[str] = []
    for name in REQUIRED:
        if not (ROOT / name).is_file():
            errors.append(f"missing {name}")
    if errors:
        print("\n".join(errors))
        return 1
    tag = pinned_tag(errors)
    if tag and "--online" in argv:
        tag_exists(tag, errors)
    n_json, n_links = json_files(errors), links(errors)
    if errors:
        print("Lab pack check failed:\n  " + "\n  ".join(errors))
        return 1
    print(f"Lab pack OK: HeLabCore {tag}, {n_json} JSON files, {n_links} relative links checked")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
