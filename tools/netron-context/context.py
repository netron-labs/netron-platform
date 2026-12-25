"""Build a bounded Markdown context bundle from local source files."""
import argparse
import re
import os
from fnmatch import fnmatch

__version__ = '1.2.0.dev0'
from pathlib import Path

EXTENSIONS = {".py", ".js", ".ts", ".tsx", ".jsx", ".html", ".css", ".md", ".rs", ".go", ".java", ".cpp", ".cs"}
SKIP = {".git", "node_modules", "venv", "dist", "build", "__pycache__", "vendor"}
SENSITIVE = re.compile(r"secret|credential|password|token|private.key|api.key", re.I)
SUSPECT = re.compile(r"-----BEGIN .*PRIVATE KEY-----|(?:api[_-]?key|password|secret|access[_-]?token)\s*[:=]\s*['\"][^'\"]+['\"]", re.I)

def export(root, budget=100000, include=(), exclude=()):
    root = Path(root).resolve()
    if not root.is_dir() or budget < 1:
        raise ValueError("Expected a directory and positive character budget")
    blocks = []
    used = 0
    def candidates():
        for directory, dirs, files in os.walk(root, followlinks=False):
            dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith(".") and not SENSITIVE.search(d) and not (Path(directory) / d).is_symlink())
            for name in sorted(files):
                yield Path(directory) / name
    for p in candidates():
        if budget - used < 12:
            break
        rel = p.relative_to(root)
        name = rel.as_posix()
        if (include and not any(fnmatch(name, pattern) for pattern in include)) or any(fnmatch(name, pattern) for pattern in exclude):
            continue
        if any(x in SKIP or x.startswith(".") or SENSITIVE.search(x) for x in rel.parts):
            continue
        if p.is_symlink() or not p.is_file() or p.suffix.lower() not in EXTENSIONS:
            continue
        if not p.resolve().is_relative_to(root):
            continue
        try:
            remaining = budget - used
            # UTF-8 uses at most four bytes per Unicode code point.
            byte_limit = remaining * 4
            if p.stat().st_size > byte_limit:
                continue
            with p.open("rb") as f:
                raw = f.read(byte_limit + 1)
            if len(raw) > byte_limit:
                continue
            data = raw.decode("utf-8")
            if len(data) > remaining:
                continue
        except (OSError, UnicodeError):
            continue
        if SUSPECT.search(data):
            continue
        fence = "`" * max(3, max(map(len, re.findall(r"`+", data)), default=0) + 1)
        block = f"## {rel.as_posix()}\n{fence}\n{data}\n{fence}\n"
        if used + len(block) <= budget:
            blocks.append(block)
            used += len(block)
    return "".join(blocks)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--version", action="version", version=__version__)
    p.add_argument("root")
    p.add_argument("--include", action="append", default=[])
    p.add_argument("--exclude", action="append", default=[])
    p.add_argument("--output", type=Path)
    p.add_argument("--budget", type=int, default=100000)
    args = p.parse_args()
    result = export(args.root, args.budget, args.include, args.exclude)
    if args.output:
        with args.output.open("x", encoding="utf-8") as f:
            f.write(result)
    else:
        print(result, end="")

if __name__ == "__main__":
    main()
