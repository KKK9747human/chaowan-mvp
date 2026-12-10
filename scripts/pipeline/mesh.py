"""极简网格工具：手写 ASCII STL（纯标准库 + 可选 numpy）。

不依赖 trimesh，保证 demo 零安装可跑。提供球/圆锥/圆柱/变换/合并/保存。
真实生产可换 trimesh/manifold3d（见 docs/03）。
"""
from __future__ import annotations
import math
from dataclasses import dataclass, field

Point = tuple[float, float, float]


def _sub(a: Point, b: Point) -> Point:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _cross(a: Point, b: Point) -> Point:
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _normal(a: Point, b: Point, c: Point) -> Point:
    n = _cross(_sub(b, a), _sub(c, a))
    l = math.sqrt(n[0] ** 2 + n[1] ** 2 + n[2] ** 2) or 1.0
    return (n[0] / l, n[1] / l, n[2] / l)


@dataclass
class Mesh:
    tris: list[tuple[Point, Point, Point]] = field(default_factory=list)

    def add_tri(self, a: Point, b: Point, c: Point) -> None:
        self.tris.append((a, b, c))

    def add_quad(self, a: Point, b: Point, c: Point, d: Point) -> None:
        self.add_tri(a, b, c)
        self.add_tri(a, c, d)

    def merge(self, other: "Mesh") -> "Mesh":
        self.tris.extend(other.tris)
        return self

    def transform(self, scale=(1, 1, 1), translate=(0, 0, 0)) -> "Mesh":
        sx, sy, sz = scale
        tx, ty, tz = translate
        out = Mesh()
        for a, b, c in self.tris:
            out.add_tri(
                (a[0] * sx + tx, a[1] * sy + ty, a[2] * sz + tz),
                (b[0] * sx + tx, b[1] * sy + ty, b[2] * sz + tz),
                (c[0] * sx + tx, c[1] * sy + ty, c[2] * sz + tz),
            )
        return out

    def bbox(self) -> tuple[Point, Point]:
        xs = [p[0] for t in self.tris for p in t]
        ys = [p[1] for t in self.tris for p in t]
        zs = [p[2] for t in self.tris for p in t]
        return ((min(xs), min(ys), min(zs)), (max(xs), max(ys), max(zs)))

    def save_ascii(self, path: str) -> None:
        lines = ["solid mesh"]
        for a, b, c in self.tris:
            n = _normal(a, b, c)
            lines.append(f"  facet normal {n[0]:.5f} {n[1]:.5f} {n[2]:.5f}")
            lines.append("    outer loop")
            for v in (a, b, c):
                lines.append(f"      vertex {v[0]:.4f} {v[1]:.4f} {v[2]:.4f}")
            lines.append("    endloop")
            lines.append("  endfacet")
        lines.append("endsolid mesh")
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")

    # ---- 基元 ----
    @staticmethod
    def sphere(center: Point, r: float, seg: int = 24, rings: int = 16) -> "Mesh":
        cx, cy, cz = center
        m = Mesh()
        def pt(i, j):
            theta = math.pi * j / rings
            phi = 2 * math.pi * i / seg
            return (cx + r * math.sin(theta) * math.cos(phi),
                    cy + r * math.sin(theta) * math.sin(phi),
                    cz + r * math.cos(theta))
        for j in range(rings):
            for i in range(seg):
                a, b = pt(i, j), pt(i + 1, j)
                c, d = pt(i, j + 1), pt(i + 1, j + 1)
                m.add_quad(a, b, d, c)
        return m

    @staticmethod
    def cone(apex: Point, base: Point, r: float, seg: int = 20) -> "Mesh":
        ax, ay, az = apex
        bx, by, bz = base
        m = Mesh()
        for i in range(seg):
            a0 = 2 * math.pi * i / seg
            a1 = 2 * math.pi * (i + 1) / seg
            p0 = (bx + r * math.cos(a0), by + r * math.sin(a0), bz)
            p1 = (bx + r * math.cos(a1), by + r * math.sin(a1), bz)
            m.add_tri(apex, p0, p1)
            m.add_tri((bx, by, bz), p1, p0)
        return m

    @staticmethod
    def cylinder(center: Point, r: float, h: float, seg: int = 24) -> "Mesh":
        cx, cy, cz = center
        m = Mesh()
        for i in range(seg):
            a0 = 2 * math.pi * i / seg
            a1 = 2 * math.pi * (i + 1) / seg
            b0 = (cx + r * math.cos(a0), cy + r * math.sin(a0), cz)
            b1 = (cx + r * math.cos(a1), cy + r * math.sin(a1), cz)
            t0 = (b0[0], b0[1], cz + h)
            t1 = (b1[0], b1[1], cz + h)
            m.add_quad(b0, b1, t1, t0)
            m.add_tri((cx, cy, cz + h), t0, t1)   # 顶
            m.add_tri((cx, cy, cz), b1, b0)       # 底
        return m


def build_beast() -> tuple[Mesh, dict[str, Mesh]]:
    """程序化构建一只 8cm 小兽，返回(整件, 分件)。

    结构：圆身 + 圆头(略扁) + 两耳(圆锥) + 圆底座。
    """
    body = Mesh.sphere((0, 0, 20), 18, 28, 20)
    head = Mesh.sphere((0, 0, 42), 16, 28, 20).transform(scale=(1, 1, 0.92))
    ear_l = Mesh.cone((-9, -3, 55), (-9, -3, 48), 4.5).transform(translate=(0, 0, 0))
    ear_r = Mesh.cone((9, -3, 55), (9, -3, 48), 4.5)
    base = Mesh.cylinder((0, 0, 1), 20, 4, 28)

    parts = {"head": head, "body": body, "ear_left": ear_l, "ear_right": ear_r, "base": base}
    whole = Mesh()
    for p in parts.values():
        whole.merge(p)
    return whole, parts


def normalize_height(mesh: Mesh, target_h: float) -> Mesh:
    (lo, hi) = mesh.bbox()
    h = hi[2] - lo[2]
    s = target_h / h
    return mesh.transform(scale=(s, s, s), translate=(0, 0, -lo[2] * s))
