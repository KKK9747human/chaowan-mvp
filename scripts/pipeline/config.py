"""方案一 demo 管线配置：角色设定 / 色板 / 打印参数。

热梗输入说明：demo 用自有原创角色（规避 IP 红线，见 docs/01）。
真实运营时把热梗转成"自有化"角色设定再进管线，不要直接用未授权 IP。
"""

PROJECT = "chaowan-demo"

# 角色资产：一款两配色，演示"一款多配色 + 批量排版"
CHARACTERS = [
    {
        "id": "mood-beast-tired",
        "name": "情绪小兽·疲惫崽",
        "mood": "疲惫 / 打工人",
        "source_meme": "原创（非外部 IP）",
        "keywords": ["圆头", "下垂眼", "腮红斑", "连帽衫", "8cm"],
        "palette": {
            "main":   {"hex": "#7C8DA6", "paint": "田宫 XF-54 暗灰蓝"},
            "accent": {"hex": "#E8B4A0", "paint": "田宫 X-28 木本棕(调肤)"},
            "detail": {"hex": "#3A3F4B", "paint": "田宫 XF-1 黑"},
            "base":   {"hex": "#EDE6DA", "paint": "田宫 XF-2 白"},
        },
    },
    {
        "id": "mood-beast-sunny",
        "name": "情绪小兽·元气崽",
        "mood": "元气 / 早安",
        "source_meme": "原创（非外部 IP）",
        "keywords": ["圆头", "弯月眼", "腮红", "连帽衫", "8cm"],
        "palette": {
            "main":   {"hex": "#F2C14E", "paint": "田宫 X-4 黄"},
            "accent": {"hex": "#E8876B", "paint": "田宫 X-27 透明红(调橘)"},
            "detail": {"hex": "#3A3F4B", "paint": "田F-1 黑".replace("田F", "田宫 XF")},
            "base":   {"hex": "#EDE6DA", "paint": "田宫 XF-2 白"},
        },
    },
]

# 打印参数（光固化 LCD，25-50um 级）
PRINT = {
    "bed_mm": [120.0, 68.0],
    "layer_mm": 0.05,
    "exposure_s": 2.4,
    "base_layers": 4,
    "target_height_mm": 80.0,
    "wall_mm": 1.2,
    "gap_mm": 6.0,
}

# 分件定义：哪些几何块独立成型（便于分色与涂装）
PARTS = ["head", "body", "ear_left", "ear_right", "base"]
