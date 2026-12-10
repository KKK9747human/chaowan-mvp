"""Mock provider：本地程序化生成占位资产，零网络、零付费。

用途：让整条管线端到端可跑、可验收。真实商业工具就绪后替换本文件，
或在 run_demo.py 里切换 provider 工厂。
"""
from __future__ import annotations
from pathlib import Path
from .base import ImageProvider, ModelProvider


class MockImageProvider(ImageProvider):
    def __init__(self, svg_art):
        self.svg_art = svg_art

    def text_to_image(self, prompt: str, out_path: Path, *, ratio: str = "3:4") -> Path:
        # 真实接入点：调商业文生图 API，把返回图存到 out_path。
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(f"<!-- mock image: {prompt[:40]} -->\n", encoding="utf-8")
        # 同时产出一张可读的 SVG 立牌（demo 可截图验收）
        svg = out_path.with_suffix(".svg")
        svg.write_text(self.svg_art.placeholder_card(prompt), encoding="utf-8")
        return out_path


class MockModelProvider(ModelProvider):
    def __init__(self, build_fn):
        self.build_fn = build_fn

    def image_to_model(self, ref_image: Path, out_path: Path, *, target_height_mm: float) -> Path:
        # 真实接入点：把 ref_image 传给商业图生3D，下载 GLB/STL 到 out_path。
        out_path.parent.mkdir(parents=True, exist_ok=True)
        whole, parts = self.build_fn()
        whole.save_ascii(str(out_path))
        return out_path
