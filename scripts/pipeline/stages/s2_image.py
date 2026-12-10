"""S2 图片资产：文生图（provider）+ 可读立牌 SVG + 提示词存档。"""
from __future__ import annotations
from pathlib import Path
from .svg_art import beast_svg
from .s1_brief import build_prompt


def run(char: dict, out_dir: Path, image_provider) -> Path:
    d = out_dir / "image"
    d.mkdir(parents=True, exist_ok=True)
    prompt = build_prompt(char)
    ref = d / f"{char['id']}-ref.png"
    image_provider.text_to_image(prompt, ref)
    (d / f"{char['id']}-card.svg").write_text(
        beast_svg(char["palette"], char["mood"], char["name"]), encoding="utf-8")
    (d / f"{char['id']}-prompt.txt").write_text(prompt, encoding="utf-8")
    return ref
