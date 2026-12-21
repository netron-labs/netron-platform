"""Build a bounded Markdown context bundle from local source files."""
import argparse
from collections import Counter
from dataclasses import dataclass
import json
import sys
import re
import os
from fnmatch import fnmatch

__version__ = '1.0.2'
from pathlib import Path

EXTENSIONS = {".py", ".js", ".ts", ".tsx", ".jsx", ".html", ".css", ".md", ".rs", ".go", ".java", ".cpp", ".cs"}
SKIP = {".git", "node_modules", "venv", "dist", "build", "__pycache__", "vendor"}
SENSITIVE = re.compile(r"secret|credential|password|token|private.key|api.key", re.I)
SUSPECT = re.compile(r"-----BEGIN .*PRIVATE KEY-----|(?:api[_-]?key|password|secret|access[_-]?token)['\"]?\s*[:=]\s*['\"][^'\"]+['\"]", re.I)

@dataclass
class Bundle:
    markdown: str
    files: list
    skipped: Counter
    budget: int

    def report(self):
        return dict(characters=len(self.markdown), budget=self.budget,
                    files=self.files, skipped=dict(self.skipped))


def build(root, budget=100000, include=(), exclude=(), omitted=()):
    root = Path(root).resolve()
    if not root.is_dir() or budget < 1:
        raise ValueError("Expected a directory and positive character budget")
    blocks, rows = [], []
    skipped = Counter()
    used = 0

    def walk_error(exc):
        if exc.filename == str(root):
            raise exc
        skipped["unreadable"] += 1

    def candidates():
        for directory, dirs, files in os.walk(root, onerror=walk_error, followlinks=False):
            safe = []
            for d in dirs:
                path = Path(directory) / d
                if d in SKIP or d.startswith(".") or SENSITIVE.search(d):
                    continue
                try:
                    # Windows junctions can point outside the project or form loops.
                    if path.is_symlink() or path.resolve() != path:
                        continue
                except (OSError, RuntimeError):
                    continue
                safe.append(d)
            dirs[:] = sorted(safe)
            for name in files:
                yield Path(directory) / name

    for p in sorted(candidates()):
        name = p.relative_to(root).as_posix()
        if p.suffix.lower() not in EXTENSIONS:
            continue
        if p.name.startswith(".") or SENSITIVE.search(p.name) or not name.isprintable():
            skipped["protected"] += 1
            continue
        if (include and not any(fnmatch(name, x) for x in include)) or any(
                fnmatch(name, x) for x in exclude):
            skipped["filtered"] += 1
            continue
        if name in omitted:
            rows.append((name, 0, "Off"))
            continue
        remaining = budget - used
        try:
            if p.is_symlink() or not p.is_file() or not p.resolve().is_relative_to(root):
                skipped["protected"] += 1
                continue
            # UTF-8 takes up to four bytes per character. Limit decoded reads too.
            if remaining <= 0 or p.stat().st_size > 4 * remaining:
                rows.append((name, 0, "Budget"))
                skipped["budget"] += 1
                continue
            with p.open(encoding="utf-8") as source:
                data = source.read(min(remaining + 1, sys.maxsize))
        except (OSError, UnicodeError, RuntimeError):
            skipped["unreadable"] += 1
            continue
        if SUSPECT.search(data) or "\x00" in data:
            skipped["protected"] += 1
            continue
        fence = "`" * max(3, max(map(len, re.findall(r"`+", data)), default=0) + 1)
        block = f"## {name}\n{fence}\n{data}\n{fence}\n"
        if len(block) > remaining:
            rows.append((name, 0, "Budget"))
            skipped["budget"] += 1
            continue
        blocks.append(block)
        rows.append((name, len(block), "Included"))
        used += len(block)
    return Bundle("".join(blocks), rows, skipped, budget)


def export(root, budget=100000, include=(), exclude=()):
    return build(root, budget, include, exclude).markdown


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--version", action="version", version=__version__)
    p.add_argument("root")
    p.add_argument("--include", action="append", default=[])
    p.add_argument("--exclude", action="append", default=[])
    p.add_argument("--output", type=Path)
    p.add_argument("--budget", type=int, default=100000)
    p.add_argument("--report", action="store_true", help="Write JSON statistics to stderr")
    args = p.parse_args()
    try:
        bundle = build(args.root, args.budget, args.include, args.exclude)
        if args.output:
            with args.output.open("x", encoding="utf-8", newline="\n") as f:
                f.write(bundle.markdown)
        else:
            print(bundle.markdown, end="")
        if args.report:
            print(json.dumps(bundle.report()), file=sys.stderr)
    except (ValueError, OSError) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
