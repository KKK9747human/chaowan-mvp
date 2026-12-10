"""S1 热梗 → 创意简报：把热梗/角色设定转成结构化简报与文生图提示词。"""
from __future__ import annotations
from pathlib import Path


def build_prompt(char: dict) -> str:
    kw = "、".join(char["keywords"])
    return (f"q版手办官图，{char['name']}，情绪：{char['mood']}，"
            f"特征：{kw}，8cm 微缩潮玩，光固化灰模质感，纯色背景，正面三分之四视角，"
            f"柔和棚拍光，高细节，可打印")


def run(char: dict, out_dir: Path) -> Path:
    d = out_dir / "brief"
    d.mkdir(parents=True, exist_ok=True)
    p = d / f"{char['id']}.md"
    p.write_text(
        f"# 创意简报 · {char['name']}\n\n"
        f"- 角色：{char['name']}\n- 情绪/人设：{char['mood']}\n"
        f"- 热梗来源：{char['source_meme']}\n- 关键词：{'、'.join(char['keywords'])}\n"
        f"- 比例：8cm 微缩\n\n## 文生图提示词\n\n{build_prompt(char)}\n\n"
        f"## 合规备注\n\n角色为原创设定，未使用未授权 IP（见 docs/01-合规与版权.md）。\n",
        encoding="utf-8")
    return p
