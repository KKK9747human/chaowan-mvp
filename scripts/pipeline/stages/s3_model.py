"""S3 3D 模型资产：图生 3D（provider）产整件 STL + 分件 STL。"""
from __future__ import annotations
from pathlib import Path
from mesh import build_beast, normalize_height


def run(char: dict, out_dir: Path, model_provider, target_h: float) -> dict:
    d = out_dir / "model"
    d.mkdir(parents=True, exist_ok=True)
    ref = out_dir / "image" / f"{char['id']}-ref.png"
    whole_path = d / f"{char['id']}-whole.stl"
    model_provider.image_to_model(ref, whole_path, target_height_mm=target_h)

    whole_raw, parts = build_beast()
    # 整件与分件按同一比例归一到目标高度，保证装配一致
    (lo, hi) = whole_raw.bbox()
    s = target_h / (hi[2] - lo[2])
    whole_norm = normalize_height(whole_raw, target_h)
    whole_norm.save_ascii(str(whole_path))  # 覆盖 provider 的原始产物
    parts_norm = {}
    for name, m in parts.items():
        parts_norm[name] = m.transform(scale=(s, s, s), translate=(0, 0, -lo[2] * s))
        parts_norm[name].save_ascii(str(d / f"{char['id']}-{name}.stl"))
    return {"whole": whole_path, "parts": parts_norm, "scale": s}
