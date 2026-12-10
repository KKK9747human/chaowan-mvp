"""程序化 SVG：角色立牌（图片资产）与分色示意（涂色规划）。

不依赖任何图形库，直接拼 SVG 文本。配色来自 config.CHARACTERS[*].palette。
"""
from __future__ import annotations


def _eyes(mood: str) -> str:
    if "疲惫" in mood:
        # 下垂眼
        return ('<path d="M70 118 q10 10 20 0" stroke="#3A3F4B" stroke-width="4" fill="none" stroke-linecap="round"/>'
                '<path d="M110 118 q10 10 20 0" stroke="#3A3F4B" stroke-width="4" fill="none" stroke-linecap="round"/>')
    # 弯月眼（元气）
    return ('<path d="M70 120 q10 -12 20 0" stroke="#3A3F4B" stroke-width="4" fill="none" stroke-linecap="round"/>'
            '<path d="M110 120 q10 -12 20 0" stroke="#3A3F4B" stroke-width="4" fill="none" stroke-linecap="round"/>')


def beast_svg(palette: dict, mood: str, name: str = "") -> str:
    main = palette["main"]["hex"]
    accent = palette["accent"]["hex"]
    detail = palette["detail"]["hex"]
    base = palette["base"]["hex"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="220" height="280" viewBox="0 0 200 260" font-family="sans-serif">
  <rect width="200" height="260" fill="#1b1f27"/>
  <text x="100" y="22" fill="#c9d1d9" font-size="13" text-anchor="middle">{name}</text>
  <polygon points="70,80 58,34 86,62" fill="{main}"/>
  <polygon points="130,80 142,34 114,62" fill="{main}"/>
  <rect x="52" y="212" width="96" height="20" rx="6" fill="{base}"/>
  <ellipse cx="100" cy="176" rx="40" ry="34" fill="{main}"/>
  <circle cx="100" cy="112" r="46" fill="{main}"/>
  {(_eyes(mood))}
  <circle cx="72" cy="132" r="8" fill="{accent}" opacity="0.75"/>
  <circle cx="128" cy="132" r="8" fill="{accent}" opacity="0.75"/>
  <path d="M92 142 q8 8 16 0" stroke="{detail}" stroke-width="3" fill="none" stroke-linecap="round"/>
  <rect x="70" y="196" width="60" height="16" rx="4" fill="{base}" opacity="0.9"/>
  <text x="100" y="252" fill="#8b949e" font-size="9" text-anchor="middle">8cm · 光固化 · 手涂</text>
</svg>'''


def placeholder_card(prompt: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="300" height="200" viewBox="0 0 300 200" font-family="sans-serif">
  <rect width="300" height="200" fill="#14181f"/>
  <rect x="20" y="20" width="260" height="160" rx="8" fill="none" stroke="#30363d" stroke-dasharray="6 6"/>
  <text x="150" y="92" fill="#c9d1d9" font-size="13" text-anchor="middle">图片资产占位</text>
  <text x="150" y="116" fill="#8b949e" font-size="10" text-anchor="middle">{prompt[:38]}</text>
  <text x="150" y="150" fill="#6e7681" font-size="9" text-anchor="middle">mock · 真实工具就绪后替换 providers/mock.py</text>
</svg>'''


def parts_svg(parts: dict, palette: dict) -> str:
    """涂色规划分色示意：每个部件一个色块 + 颜料标签。"""
    color_map = {"head": "main", "body": "main", "ear_left": "accent",
                 "ear_right": "accent", "base": "base"}
    x = 20
    blocks = []
    for name, _ in parts.items():
        key = color_map.get(name, "main")
        he = palette[key]["hex"]
        paint = palette[key]["paint"]
        blocks.append(f'''<rect x="{x}" y="60" width="70" height="70" rx="8" fill="{he}" stroke="#30363d"/>
  <text x="{x+35}" y="150" fill="#c9d1d9" font-size="10" text-anchor="middle">{name}</text>
  <text x="{x+35}" y="166" fill="#8b949e" font-size="8" text-anchor="middle">{paint}</text>''')
        x += 92
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="560" height="210" viewBox="0 0 560 210" font-family="sans-serif">
  <rect width="560" height="210" fill="#1b1f27"/>
  <text x="20" y="34" fill="#c9d1d9" font-size="13">涂色规划 · 分件配色</text>
  {''.join(blocks)}
</svg>'''
