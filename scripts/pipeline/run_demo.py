#!/usr/bin/env python3
"""方案一 demo 管线：热梗 → 图片资产 → 3D模型 → 涂色规划 → 灰模打印。

用法：
    cd E:/code/chaowan-mvp/scripts/pipeline
    python run_demo.py

产物在 output/，含每角色的分阶段文件与 index.html 总览。
商业工具就绪后，把 providers/mock.py 换成真实实现即可，其余不动。
"""
from __future__ import annotations
import sys, json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import config
from mesh import build_beast
from providers.mock import MockImageProvider, MockModelProvider
from stages import s1_brief, s2_image, s3_model, s4_paintplan, s5_print
from stages.svg_art import beast_svg
import stages.svg_art as svg_art

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "output"


def run_char(char, image_provider, model_provider):
    d = OUT / char["id"]
    d.mkdir(parents=True, exist_ok=True)
    brief = s1_brief.run(char, d)
    ref = s2_image.run(char, d, image_provider)
    model = s3_model.run(char, d, model_provider, config.PRINT["target_height_mm"])
    paint = s4_paintplan.run(char, d, model["parts"])
    print_ = s5_print.run(char, d, model["parts"], config.PRINT)
    return {"char": char, "dir": d, "brief": brief, "ref": ref,
            "model": model, "paint": paint, "print": print_}


def index_html(results):
    cards = []
    for r in results:
        c = r["char"]
        d = r["dir"]
        def rel(p): return str(Path(p).relative_to(OUT)).replace("\\", "/")
        cards.append(f'''
  <section>
    <h2>{c['name']} <span class="mood">{c['mood']}</span></h2>
    <div class="row">
      <figure><figcaption>图片资产 · 立牌</figcaption><img src="{rel(d/'image'/ (c['id']+'-card.svg'))}"/></figure>
      <figure><figcaption>涂色规划 · 分件配色</figcaption><img src="{rel(d/'paint'/ (c['id']+'-parts.svg'))}"/></figure>
      <figure><figcaption>灰模打印 · 床排版</figcaption><img src="{rel(d/'print'/ (c['id']+'-bed.svg'))}"/></figure>
    </div>
    <table>
      <tr><th>阶段</th><th>产物</th><th>关键指标</th></tr>
      <tr><td>S1 简报</td><td><a href="{rel(r['brief'])}">{r['brief'].name}</a></td><td>文生图提示词已生成</td></tr>
      <tr><td>S2 图片</td><td>{rel(d/'image'/(c['id']+'-prompt.txt'))}</td><td>热梗已自有化</td></tr>
      <tr><td>S3 模型</td><td>{rel(d/'model'/(c['id']+'-whole.stl'))}</td><td>整件+5分件 STL，高度{config.PRINT['target_height_mm']:.0f}mm</td></tr>
      <tr><td>S4 涂色</td><td>{rel(r['paint']['csv'])}</td><td>涂装工时 {r['paint']['total_minutes']}min/只</td></tr>
      <tr><td>S5 打印</td><td>{rel(r['print']['plan'])}</td><td>墙钟打印 {r['print']['data']['wall_clock_min']}min + 后处理 {r['print']['data']['post_min']}min</td></tr>
    </table>
  </section>''')
    return f'''<!doctype html><html lang="zh"><head><meta charset="utf-8">
<title>方案一 · 生产线 demo</title>
<style>
 body{{background:#0d1117;color:#c9d1d9;font:14px/1.6 -apple-system,"Segoe UI",sans-serif;margin:0;padding:32px}}
 h1{{font-size:20px;border-bottom:1px solid #30363d;padding-bottom:12px}}
 h2{{font-size:15px;margin-top:28px}} .mood{{color:#8b949e;font-weight:400;font-size:12px}}
 .row{{display:flex;gap:16px;flex-wrap:wrap}} figure{{margin:0}} figcaption{{color:#8b949e;font-size:12px;margin-bottom:4px}}
 img{{background:#161b22;border:1px solid #30363d;border-radius:6px;max-width:280px;height:auto;display:block}}
 table{{border-collapse:collapse;margin-top:12px;font-size:12px}} td,th{{border:1px solid #30363d;padding:4px 10px;text-align:left}}
 th{{background:#161b22}} a{{color:#58a6ff}} .meta{{color:#8b949e;font-size:12px;margin-bottom:8px}}
</style></head><body>
<h1>方案一 · 生产线 demo <span class="meta">热梗 → 图片 → 3D → 涂色 → 灰模打印</span></h1>
<p class="meta">生成时间 {__import__('datetime').datetime.now().isoformat(timespec='seconds')}｜商业工具为 mock，接口见 providers/base.py</p>
{''.join(cards)}
</body></html>'''


def main():
    image_p = MockImageProvider(svg_art)
    model_p = MockModelProvider(build_beast)
    results = [run_char(c, image_p, model_p) for c in config.CHARACTERS]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text(index_html(results), encoding="utf-8")
    summary = [{"char": r["char"]["id"],
                "paint_min": r["paint"]["total_minutes"],
                "print_min": r["print"]["data"]["wall_clock_min"],
                "post_min": r["print"]["data"]["post_min"]} for r in results]
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print(f"\n总览: {OUT / 'index.html'}")


if __name__ == "__main__":
    main()
