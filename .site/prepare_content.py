#!/usr/bin/env python3
"""Prepare the vault for the web build. Runs in GitHub Actions only.

1. Creates a small page next to every PDF / attachment, so files show up in the
   web app's explorer, folder listings and search (Quartz only lists notes).
2. Creates a home page (index.md) if the vault doesn't have one.

These files are written into the CI checkout, never into your real vault.
Local test:  python .site/prepare_content.py <copy-of-vault> --force
"""
import os
import sys
from pathlib import Path

ICONS = {".pdf": "📄", ".zip": "🗜️", ".pptx": "📊", ".docx": "📝", ".xlsx": "📈", ".ipynb": "📓"}
SKIP_DIRS = {"private", "templates"}


def human_size(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
        n /= 1024


def visible(path: Path, root: Path) -> bool:
    parts = path.relative_to(root).parts
    return not any(p.startswith(".") or p in SKIP_DIRS for p in parts)


def yaml_str(s: str) -> str:
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


GENERATED: set = set()


def make_attachment_pages(root: Path) -> int:
    count = 0
    for f in sorted(root.rglob("*")):
        ext = f.suffix.lower()
        if not f.is_file() or ext not in ICONS or not visible(f, root):
            continue
        stub = f.with_name(f"{f.stem} ({ext[1:].upper()}).md")
        if stub.exists():
            continue
        rel = f.relative_to(root).as_posix()
        size = human_size(f.stat().st_size)
        lines = [
            "---",
            f"title: {yaml_str(ICONS[ext] + ' ' + f.stem)}",
            "attachment: true",
            "---",
            "",
            f'<p class="attachment-meta">{ext[1:].upper()} · {size}</p>',
            "",
        ]
        if ext == ".pdf":
            # postprocess.py adds an "Open PDF" button above the embed
            lines += [f"![[{rel}]]"]
        else:
            lines += [f"[[{rel}|Download {f.name} ↓]]"]
        stub.write_text("\n".join(lines) + "\n", encoding="utf-8")
        GENERATED.add(stub)
        count += 1
    return count


def make_home(root: Path) -> bool:
    if (root / "index.md").exists():
        return False
    md = ["---", 'title: "Study Vault"', "---", ""]

    overviews = sorted(
        p for p in root.rglob("* Overview.md") if visible(p, root)
    )
    if overviews:
        md += ["## Courses", ""]
        for p in overviews:
            name = p.stem.removesuffix(" Overview")
            md.append(f"- [[{p.relative_to(root).with_suffix('').as_posix()}|{name}]]")
        md.append("")

    top_notes = sorted(p for p in root.glob("*.md") if p.name != "index.md")
    if top_notes:
        md += ["## Notes", ""]
        md += [f"- [[{p.stem}]]" for p in top_notes]
        md.append("")

    # notes in other top-level folders (e.g. Books/) that hold no course overviews
    course_roots = {p.relative_to(root).parts[0] for p in overviews}
    other = sorted(
        p for p in root.glob("*/**/*.md")
        if visible(p, root)
        and p not in GENERATED
        and p.relative_to(root).parts[0] not in course_roots
        and len(p.relative_to(root).parts) <= 3
    )
    if other:
        md += ["## Other", ""]
        md += [f"- [[{p.relative_to(root).with_suffix('').as_posix()}|{p.stem}]]" for p in other]
        md.append("")

    (root / "index.md").write_text("\n".join(md), encoding="utf-8")
    return True


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not os.environ.get("GITHUB_ACTIONS") and "--force" not in sys.argv:
        sys.exit("Refusing to run outside CI (it would add files to your vault). Use --force on a copy.")
    root = Path(args[0] if args else ".").resolve()
    n = make_attachment_pages(root)
    home = make_home(root)
    print(f"Created {n} attachment pages; home page {'created' if home else 'already exists'}.")


if __name__ == "__main__":
    main()
