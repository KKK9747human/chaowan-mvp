"""Provider 抽象层：把"文生图 / 图生3D"抽象成可替换接口。

demo 用 mock（本地程序化生成）。接真实商业工具时只实现这里的方法，
管线其余部分不动。候选（用户自行选型，本仓库不绑定任何付费服务）：
  文生图：即梦 / 可灵 / Midjourney / LongCat 多模态
  图生3D：Tripo / Meshy / Rodin / 商汤元萝卜
"""
from __future__ import annotations
from abc import ABC, abstractmethod
from pathlib import Path


class ImageProvider(ABC):
    @abstractmethod
    def text_to_image(self, prompt: str, out_path: Path, *, ratio: str = "3:4") -> Path:
        """按提示词生成参考图/官图。"""


class ModelProvider(ABC):
    @abstractmethod
    def image_to_model(self, ref_image: Path, out_path: Path, *, target_height_mm: float) -> Path:
        """由参考图生成可打印网格（GLB/STL）。"""
