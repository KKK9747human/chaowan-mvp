"""S5 灰模打印：分件排版到打印床 + 支撑/曝光/工时 → print-plan.json + 排版 SVG。"""
from __future__ import annotations
from pathlib import Path
import json, math


def run(char: dict, out_dir: Path, parts: dict, print_cfg: dict) -> dict:
    d = out_dir / "print"
    d.mkdir(parents=True, exist_ok=True)
    bed_w, bed_h = print_cfg["bed_mm"]
    gap = print_cfg["gap_mm"]
    layer = print_cfg["layer_mm"]
    exp = print_cfg["exposure_s"]
    base_layers = print_cfg["base_layers"]

    placed = []
    x, y, row_h = gap, gap, 0.0
    for name, mesh in parts.items():
        (lo, hi) = mesh.bbox()
        w, dep = hi[0] - lo[0], hi[1] - lo[1]
        hgt = hi[2] - lo[2]
        if x + w > bed_w - gap:
            x, y, row_h = gap, y + row_h + gap, 0.0
        layers = math.ceil(hgt / layer)
        supports = max(1, math.ceil((w * dep) / 400.0))
        print_s = layers * exp + base_layers * exp * 3
        post_min = 20
        placed.append({
            "part": name, "x_mm": round(x, 1), "y_mm": round(y, 1),
            "w_mm": round(w, 1), "d_mm": round(dep, 1), "h_mm": round(hgt, 1),
            "layers": layers, "supports": supports,
            "print_min": round(print_s / 60, 1), "post_min": post_min,
        })
        x += w + gap
        row_h = max(row_h, dep)

    plan = {
        "char": char["id"], "bed_mm": print_cfg["bed_mm"],
        "layer_mm": layer, "exposure_s": exp, "base_layers": base_layers,
        "parts": placed,
        # 分件同床并行：墙钟≈最慢一件；机器累计=各件之和
        "wall_clock_min": round(max(p["print_min"] for p in placed), 1),
        "total_print_min": round(sum(p["print_min"] for p in placed), 1),
        "post_min": 20,  # 整件一次后处理（清洗/拆支撑/二次固化），不按分件累加
    }
    plan_path = d / f"{char['id']}-printplan.json"
    plan_path.write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
    svg_path = d / f"{char['id']}-bed.svg"
    svg_path.write_text(_bed_svg(plan, bed_w, bed_h), encoding="utf-8")
    return {"plan": plan_path, "svg": svg_path, "data": plan}


def _bed_svg(plan, bed_w, bed_h) -> str:
    rects = []
    for p in plan["parts"]:
        rects.append(
            f'  <rect x="{p["x_mm"]}" y="{p["y_mm"]}" width="{p["w_mm"]}" height="{p["d_mm"]}" '
            f'fill="none" stroke="#58a6ff" stroke-width="1.5"/>'
            f'\n  <text x="{p["x_mm"]+2}" y="{p["y_mm"]+10}" fill="#c9d1d9" font-size="6">{p["part"]}</text>'
            f'\n  <circle cx="{p["x_mm"]+p["w_mm"]/2}" cy="{p["y_mm"]+p["d_mm"]/2}" r="1.2" fill="#f85149"/>')
    scale = 3.2
    h = bed_h * scale + 44
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{bed_w*scale}" height="{h}" viewBox="0 0 {bed_w*scale} {h}" font-family="sans-serif">
  <rect width="{bed_w*scale}" height="{h}" fill="#1b1f27"/>
  <text x="10" y="16" fill="#c9d1d9" font-size="10">打印床排版 {bed_w}×{bed_h}mm · 层厚{plan['layer_mm']}mm · 曝光{plan['exposure_s']}s</text>
  <g transform="translate(10,24) scale({scale})">
  <rect x="0" y="0" width="{bed_w}" height="{bed_h}" fill="#0d1117" stroke="#30363d"/>
{chr(10).join(rects)}
  </g>
  <text x="10" y="{bed_h*scale+40}" fill="#8b949e" font-size="8">红点=支撑中心 · 墙钟打印 {plan['wall_clock_min']}min + 后处理 {plan['post_min']}min</text>
</svg>'''
