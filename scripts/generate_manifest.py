#!/usr/bin/env python3
import json, re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
STICKERS = ROOT / "stickers"
SUPPORTED = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif"}

def natural_key(value):
    return [int(part) if part.isdigit() else part.casefold() for part in re.split(r"(\d+)", value)]

def main():
    STICKERS.mkdir(parents=True, exist_ok=True)
    files = [p for p in STICKERS.rglob("*") if p.is_file() and p.name != "manifest.json" and p.suffix.lower() in SUPPORTED and not any(x.startswith(".") for x in p.relative_to(STICKERS).parts)]
    files.sort(key=lambda p: natural_key(p.relative_to(STICKERS).as_posix()))
    items, categories = [], set()
    for index, path in enumerate(files, 1):
        rel = path.relative_to(STICKERS).as_posix()
        category = path.parent.relative_to(STICKERS).as_posix()
        if category == ".": category = "未分类"
        categories.add(category)
        items.append({"id": rel, "index": index, "category": category, "filename": path.name, "name": path.stem, "extension": path.suffix.lower()[1:], "bytes": path.stat().st_size, "url": "stickers/" + quote(rel, safe="/-_.~")})
    payload = {"version": 1, "total": len(items), "categories": sorted(categories, key=natural_key), "items": items}
    (STICKERS / "manifest.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Indexed {len(items)} stickers in {len(categories)} collections")

if __name__ == "__main__":
    main()
