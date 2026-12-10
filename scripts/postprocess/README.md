# postprocess · 建模后工程化处理管线（骨架）

> 目标：把商业 AI 出模件（OBJ/STL）自动修复、抽壳打孔、检测、分件、排版加支撑并批量导出打印文件。
> 定位：**AI 只出模，工程化交给脚本**。本仓库当前仅提供骨架与接口，不含重型依赖。

## 1. 依赖

必装（轻量）：

```txt
trimesh>=4.0
numpy>=1.24
numpy-stl>=3.0      # 兼容旧 .stl 读写（可选）
PyYAML>=6.0
```

可选（更快更稳的布尔/修复后端，不装则回退 trimesh 自带后端）：

```txt
manifold3d>=2.5
pymeshlab>=2023.12  # 高级修复（可选）
```

安装：`pip install -r requirements.txt`（**不下载大模型、不装重型框架**）。

## 2. 目录结构

```
scripts/postprocess/
├── README.md
├── requirements.txt
├── config/default.yaml
├── postprocess/
│   ├── io.py
│   ├── repair.py
│   ├── shelling.py
│   ├── inspect.py
│   ├── split.py
│   ├── layout.py
│   ├── export.py
│   └── pipeline.py
└── cli.py
```

## 3. 用法

```bash
# 单只：修复→抽壳打孔→检测→导出
python cli.py process input.obj --config config/default.yaml --out out/

# 批量：整个目录
python cli.py batch raw/ --config config/default.yaml --out out/ --report report.json

# 仅检测（不改动）
python cli.py inspect input.obj --min-wall 1.2
```

`config/default.yaml` 关键项：

```yaml
wall_thickness_mm: 1.5
min_wall_mm: 1.2
wire_hole_mm: 2.0
magnet_socket: {dia_mm: 6.0, depth_mm: 2.0}
target_height_cm: [5, 10]
bed_xy_mm: [192, 120]
support: {tip_mm: 0.3, density: 0.6}
```

## 4. 模块接口（骨架）

```python
def load_mesh(path: str) -> trimesh.Trimesh: ...
def save_mesh(mesh, path: str, fmt: str = "stl") -> None: ...

def find_nonmanifold_edges(mesh) -> np.ndarray: ...
def repair_mesh(mesh, method: str = "manifold3d") -> trimesh.Trimesh: ...

def hollow_shell(mesh, thickness_mm: float, drain_holes: list) -> trimesh.Trimesh: ...
def add_hole(mesh, center, direction, diameter_mm, depth_mm) -> trimesh.Trimesh: ...
def add_magnet_socket(mesh, center, dia_mm: float = 6.0, depth_mm: float = 2.0) -> trimesh.Trimesh: ...

def check_wall_thickness(mesh, min_mm: float) -> Report: ...
def check_watertight(mesh) -> bool: ...
def measure_bounds(mesh) -> tuple[np.ndarray, np.ndarray]: ...

def split_by_color(mesh, parts: list[PartSpec]) -> dict[str, trimesh.Trimesh]: ...
def auto_layout(meshes, bed_xy, gap_mm: float = 3.0, sort_by: str = "height") -> list[Placement]: ...
def add_supports(placement, tip_mm: float = 0.3, density: float = 0.6) -> Placement: ...

def export_batch(items, out_dir: str, fmt: str = "stl") -> list[Path]: ...
def run_pipeline(cfg: dict, inputs: list[str]) -> Summary: ...
```

## 5. 流程与输出

```
AI 出模(OBJ/STL) → 修复 → 抽壳/打孔 → 检测(水密/壁厚/尺寸)
→ 分件 → 排版(按高度排序+摆角) → 加支撑 → 导出(STL/3MF) + 报告
```

每只输出一份报告（问题边数、最小壁厚、实际尺寸、分件清单），作为良率回溯依据。
正式切片建议导出 STL 后由 ChiTuBox / Lychee 处理（其自动支撑可固化为预设）。

## 6. 边界与非目标

- **不做**生成式模型训练/微调；出模由商业工具完成。
- 自动支撑为兜底，复杂件以切片软件自动支撑为准。
- 涉及电气（磁控 LED）的腔体与走线以人工终检为准。
