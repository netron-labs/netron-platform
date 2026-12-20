"""Build a bounded Markdown context bundle from local source files."""
import argparse
import re
from pathlib import Path

EXTENSIONS = {".py", ".js", ".ts", ".tsx", ".jsx", ".html", ".css", ".md", ".rs", ".go", ".java", ".cpp", ".cs"}
SKIP = {".git", "node_modules", "venv", "dist", "build", "__pycache__", "vendor"}
SENSITIVE = re.compile(r"secret|credential|password|token|private.key|api.key", re.I)
SUSPECT = re.compile(r"-----BEGIN .*PRIVATE KEY-----|(?:api[_-]?key|password|secret|access[_-]?token)\s*[:=]\s*['\"][^'\"]+['\"]", re.I)

def export(root, budget=100000):
    root = Path(root).resolve()
    if not root.is_dir() or budget < 1:
        raise ValueError("Expected a directory and positive character budget")
    blocks = []
    used = 0
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root)
        if any(x in SKIP or x.startswith(".") or SENSITIVE.search(x) for x in rel.parts):
            continue
        if p.is_symlink() or not p.is_file() or p.suffix.lower() not in EXTENSIONS:
            continue
        if not p.resolve().is_relative_to(root):
            continue
        try:
            if p.stat().st_size > budget:
                continue
            data = p.read_text(encoding="utf-8")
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
    p.add_argument("root")
    p.add_argument("--budget", type=int, default=100000)
    args = p.parse_args()
    print(export(args.root, args.budget), end="")

if __name__ == "__main__":
    main()
