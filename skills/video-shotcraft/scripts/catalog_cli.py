"""Unified on-demand search & reader for both 341 Visual Style Prompts (code-animation-prompts)
and 124 Remotion Shot Recipe Cards (video-shotcraft). Python 3.9+ stdlib only.

Usage:
  python catalog_cli.py search 水墨
  python catalog_cli.py search 粒子 --type style --series AG
  python catalog_cli.py search 扇形 --type shot --category ui-entrance
  python catalog_cli.py show B3
  python catalog_cli.py show card-stack
  python catalog_cli.py list --type style --series Z
  python catalog_cli.py list --type shot --category opening
"""
import argparse
import json
import sys
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
STYLE_ROOT = SKILL_ROOT / "assets" / "style-library"
STYLE_CATALOG = STYLE_ROOT / "style-catalog.json"
SHOT_CATALOG = SKILL_ROOT / "gallery" / "api" / "library.json"


def load_styles():
    data = json.loads(STYLE_CATALOG.read_text(encoding="utf-8"))
    entries = []
    for e in data["entries"]:
        rel_file = e["file"].replace("assets/library/", "")
        rel_img = e["image"].replace("assets/library/", "") if e.get("image") else ""
        entries.append({
            "kind": "style",
            "id": e["id"],
            "name": e["name"],
            "series": e["series"],
            "category": e["category"],
            "description": e.get("description", ""),
            "fit": e.get("fit", ""),
            "tags": e.get("tags", []),
            "has_image": bool(rel_img),
            "abs_path": str((STYLE_ROOT / "library" / rel_file).resolve()),
            "image_path": str((STYLE_ROOT / "library" / rel_img).resolve()) if rel_img else "",
        })
    return entries, data["series"]


def load_shots():
    data = json.loads(SHOT_CATALOG.read_text(encoding="utf-8"))
    cats = data.get("categories", {})
    entries = []
    for c in data["cards"]:
        style_keys = [s.get("key", "") for s in c.get("styles", []) if s.get("key")]
        cat = c.get("category", "other")
        cat_zh = cats.get(cat, {}).get("zh", cat)
        entries.append({
            "kind": "shot",
            "id": c["name"],
            "name": c["name"],
            "series": cat,
            "category": f"{cat} ({cat_zh})",
            "description": c.get("summary", ""),
            "fit": c.get("use", ""),
            "duration": c.get("duration", ""),
            "energy": c.get("energy", ""),
            "styles": style_keys,
            "tags": [cat, cat_zh, *style_keys, *c.get("tags", [])],
            "abs_path": str((SKILL_ROOT / c["source"]).resolve()),
        })
    return entries, cats


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["search", "show", "list"])
    parser.add_argument("query", nargs="?", default="")
    parser.add_argument("--type", dest="item_type", choices=["all", "style", "shot"], default="all")
    parser.add_argument("--series", help="Style series: AG, M, K, Z, H, L, V, X, R, O")
    parser.add_argument("--category", help="Shot category: opening, camera, ui-entrance, interaction, data, typography, effects, rhythm, transition, outro")
    parser.add_argument("--limit", type=int, default=25)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    styles, _ = load_styles()
    shots, _ = load_shots()

    pool = []
    if args.item_type in ("all", "style") and not args.category:
        s_rows = styles
        if args.series:
            ser = args.series.upper()
            s_rows = [r for r in s_rows if r["series"] == ser]
        pool.extend(s_rows)
    if args.item_type in ("all", "shot") and not args.series:
        sh_rows = shots
        if args.category:
            cat = args.category.lower()
            sh_rows = [r for r in sh_rows if r["series"].lower() == cat]
        pool.extend(sh_rows)

    q = args.query.casefold().strip()
    if args.command == "show":
        if not q:
            parser.error("ID or shot card name is required for 'show'")
        exact = [r for r in pool if r["id"].casefold() == q or q in [sk.casefold() for sk in r.get("styles", [])]]
        if not exact:
            print(f"Not found: {args.query}", file=sys.stderr)
            return 1
        item = exact[0]
        if args.json:
            print(json.dumps(item, ensure_ascii=False, indent=2))
        else:
            print(f"=== [{item['kind'].upper()}] {item['id']} — {item['name']} ({item['category']}) ===")
            print(f"Path: {item['abs_path']}\n")
            print(Path(item["abs_path"]).read_text(encoding="utf-8"))
        return 0

    if args.command == "search":
        if not q:
            parser.error("Query is required for 'search'")
        terms = q.split()
        matched = []
        for r in pool:
            hay = " ".join([r["id"], r["name"], r["category"], r["description"], r["fit"], *r.get("tags", [])]).casefold()
            if all(t in hay for t in terms):
                matched.append(r)
        matched.sort(key=lambda r: (r["id"].casefold() != q, r["kind"] != "shot"))
        pool = matched

    if not pool:
        print("No matching styles or shot cards.", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(pool[:args.limit], ensure_ascii=False, indent=2))
        return 0

    for r in pool[:args.limit]:
        tag = f"STYLE/{r['series']}" if r["kind"] == "style" else f"SHOT/{r['series']}"
        extra = ("有静帧" if r.get("has_image") else "文字参考") if r["kind"] == "style" else r.get("duration", "")
        print(f"[{tag:15}] {r['id']}  {r['name']}  ({extra})")
        desc = (r["description"] or "").replace("\n", " ")[:92]
        print(f"                  {desc}")
    print(f"\n共匹配 {len(pool)} 条，当前显示 {min(len(pool), args.limit)} 条。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
