#!/usr/bin/env python3
"""Sync and validate this repository's packaged skills (standard library only)."""

import argparse
import json
from pathlib import Path
import re
from statistics import median
import subprocess
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = "maintenance/shared-contract.md"
START = "<!-- shared-contract:start -->"
END = "<!-- shared-contract:end -->"
NAME_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
# This is a destination check, not a general Markdown parser. Use angle
# brackets or percent encoding for paths with spaces or parentheses.
LINK_DESTINATION = r"(<[^<>\r\n]+>|[^\s<>()]+)"
LINK_TITLE = r"""(?:"(?:\\.|[^"\\\r\n])*"|'(?:\\.|[^'\\\r\n])*'|\((?:\\.|[^()\\\r\n])*\))"""
INLINE_LINK_RE = re.compile(r"\]\([ \t\n]*" + LINK_DESTINATION + r"(?:[ \t\n]+" + LINK_TITLE + r")?[ \t\n]*\)")
REFERENCE_LINK_RE = re.compile(
    r"^ {0,3}\[(?!\^)[^\]\r\n]+\]:[ \t]*(?:\n[ \t]*)?" + LINK_DESTINATION + r"(?=\s|$)",
    re.MULTILINE,
)
ICON_RE = re.compile(r"^\s*icon_(?:small|large):\s*(\S+)\s*$", re.MULTILINE)
CORE_WORD_LIMIT = 155
ENTRY_WORD_LIMIT = 750


def words(text):
    return len(text.split())


def render_contract(text, contract):
    if text.count(START) != 1 or text.count(END) != 1:
        raise ValueError("expected one pair of shared contract markers")
    before, _, rest = text.partition(START)
    _, end, after = rest.partition(END)
    if not end:
        raise ValueError("shared contract markers are reversed")
    return f"{before}{START}\n{contract.strip()}\n{END}{after}"


def check_frontmatter(path, text):
    # Project convention: two scalar YAML fields, plain name and JSON-quoted
    # description. This is intentionally not a general YAML parser.
    if not text.startswith("---\n"):
        raise ValueError("expected YAML frontmatter")
    frontmatter, delimiter, body = text[4:].partition("\n---\n")
    fields = frontmatter.splitlines()
    if not delimiter or not body.strip() or len(fields) != 2:
        raise ValueError("expected name and description frontmatter, then a body")
    if not fields[0].startswith("name: ") or not fields[1].startswith("description: "):
        raise ValueError("expected name and description fields, in that order")
    name = fields[0].removeprefix("name: ")
    if not name or len(name) > 64 or not NAME_RE.fullmatch(name) or name != path.parent.name:
        raise ValueError("skill name must match its directory and the Agent Skills naming rules")
    try:
        description = json.loads(fields[1].removeprefix("description: "))
    except json.JSONDecodeError as exc:
        raise ValueError("description must be a JSON-quoted YAML string") from exc
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ValueError("description must be a non-empty string of at most 1024 characters")


def check_target(source, boundary, target, base=None):
    url = urlsplit(target.strip("<>\"'"))
    if url.scheme or url.netloc or not url.path:
        return None
    path = ((base or source.parent) / unquote(url.path)).resolve()
    if not path.is_relative_to(boundary.resolve()) or not path.exists():
        return f"{source.name}: missing or out-of-package reference: {target}"
    return None


def check_package(skill):
    for path in sorted(skill.rglob("*.md")):
        markdown = path.read_text(encoding="utf-8")
        targets = INLINE_LINK_RE.findall(markdown) + REFERENCE_LINK_RE.findall(markdown)
        for target in targets:
            if error := check_target(path, skill, target):
                yield error
    metadata = skill / "agents/openai.yaml"
    if metadata.is_file():
        for target in ICON_RE.findall(metadata.read_text(encoding="utf-8")):
            if error := check_target(metadata, skill, target, base=skill):
                yield error


def files(root):
    # Include malformed/new package dirs so a missing SKILL.md is a failure.
    return sorted(p / "SKILL.md" for p in root.glob("laravel-*") if p.is_dir())


def sync_or_check(root, write=False):
    contract = (root / CONTRACT).read_text(encoding="utf-8")
    skills = files(root)
    errors, updates = [], {}
    if not skills:
        errors.append("no skill packages found")
    if words(contract) > CORE_WORD_LIMIT:
        errors.append(f"shared contract exceeds {CORE_WORD_LIMIT} words")
    for path in skills:
        try:
            raw = path.read_text(encoding="utf-8")
            check_frontmatter(path, raw)
            rendered = render_contract(raw, contract)
            if words(rendered) > ENTRY_WORD_LIMIT:
                errors.append(f"{path.parent.name}: exceeds {ENTRY_WORD_LIMIT} entrypoint words")
            if rendered != raw:
                if write:
                    updates[path] = rendered
                else:
                    errors.append(f"{path.parent.name}: shared contract stale; run python3 scripts/skills.py sync")
            errors.extend(f"{path.parent.name}/{err}" for err in check_package(path.parent))
        except (OSError, ValueError) as exc:
            errors.append(f"{path.parent.name}: {exc}")
    if errors:
        return errors, 0
    for path, content in updates.items():
        path.write_text(content, encoding="utf-8")
    return [], len(updates)


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True)


def show_stats(root, base=None):
    paths = files(root)
    counts = [words(path.read_text(encoding="utf-8")) for path in paths]
    if not counts:
        raise ValueError("no skill packages found")
    print(f"{len(counts)} entrypoints: {sum(counts):,} words total, "
          f"{median(counts):g} median, {min(counts)}–{max(counts)} range")
    print(f"Shared contract: {words((root / CONTRACT).read_text(encoding='utf-8'))} words per entrypoint")
    if base:
        tree = git(root, "rev-parse", "--verify", "--end-of-options", f"{base}^{{tree}}").strip()
        entries = git(root, "ls-tree", "-r", "--name-only", tree).splitlines()
        baseline = [words(git(root, "show", f"{tree}:{path}"))
                    for path in entries if re.fullmatch(r"laravel-[^/]+/SKILL\.md", path)]
        if not baseline or not sum(baseline):
            raise ValueError("baseline has no non-empty skill entrypoints")
        delta = (sum(counts) / sum(baseline) - 1) * 100
        print(f"Baseline {base}: {len(baseline)} entrypoints, {sum(baseline):,} words total, "
              f"{median(baseline):g} median; current total {delta:+.1f}%")
    print("Whitespace-delimited file words, not model tokens; references excluded.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("check", help="validate packages and shared block drift")
    commands.add_parser("sync", help="rewrite marked shared blocks")
    commands.add_parser("stats", help="print entrypoint context size")
    commands.choices["stats"].add_argument("--base", help="optional local Git baseline ref")
    args = parser.parse_args()
    try:
        if args.command == "stats":
            show_stats(ROOT, args.base)
            return 0
        errors, updated = sync_or_check(ROOT, write=args.command == "sync")
        if errors:
            parser.exit(1, "\n".join(errors) + "\n")
        print(f"Checked {len(files(ROOT))} skill packages; {updated} shared blocks updated.")
        return 0
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
