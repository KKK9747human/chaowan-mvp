"""S4 涂色规划：分件 → 配色/颜料映射 → CSV + 分色 SVG + 涂刷工时。"""
from __future__ import annotations
from pathlib import Path
import csv
from .svg_art import parts_svg

COLOR_MAP = {"head": "main", "body": "main", "ear_left": "accent",
             "ear_right": "accent", "base": "base"}
ORDER = {"base": 1, "body": 2, "head": 3, "ear_left": 4, "ear_right": 5}
PAINT_MIN = {"base": 3, "body": 8, "head": 10, "ear_left": 3, "ear_right": 3}


def run(char: dict, out_dir: Path, parts: dict) -> dict:
    d = out_dir / "paint"
    d.mkdir(parents=True, exist_ok=True)
    rows = []
    for name in parts:
        key = COLOR_MAP.get(name, "main")
        pal = char["palette"][key]
        rows.append({
            "part": name, "role": key, "hex": pal["hex"], "paint": pal["paint"],
            "order": ORDER.get(name, 9), "minutes": PAINT_MIN.get(name, 5),
        })
    rows.sort(key=lambda r: r["order"])
    csv_path = d / f"{char['id']}-paintplan.csv"
    with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    svg_path = d / f"{char['id']}-parts.svg"
    svg_path.write_text(parts_svg(parts, char["palette"]), encoding="utf-8")
    total = sum(r["minutes"] for r in rows)
    return {"csv": csv_path, "svg": svg_path, "total_minutes": total, "rows": rows}
