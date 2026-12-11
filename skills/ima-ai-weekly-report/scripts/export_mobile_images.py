#!/usr/bin/env python3
"""把周报 HTML 输出为适合手机阅读的竖图（默认单张全图）。

用法:
  python export_mobile_images.py <report.html> [--width 430] [--scale 2]
                                  [--out-dir <dir>] [--edge <msedge.exe>] [--split]

规则: 固定手机宽度、正文 16px、左对齐自然换行、长英文/数字可断行；
      默认输出单张 <报告名>_手机.png；--split 时按分类分张。
      高度用 headless dump-dom 实测，不裁切内容。
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

EDGE_DEFAULT = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

MOBILE_CSS = """
  *{box-sizing:border-box;}
  html,body{margin:0;padding:0;background:#fff;width:{width}px;overflow-x:hidden;}
  body{
    color:#1f2d3d;
    font-family:"PingFang SC","Microsoft YaHei","Segoe UI",Arial,sans-serif;
    font-size:16px;
    line-height:1.75;
    -webkit-font-smoothing:antialiased;
  }
  .page{width:{width}px;padding:0 16px 24px;border-top:4px solid #2a5b8c;}
  header{padding:20px 0 16px;border-bottom:1px solid #dde7f1;}
  h1{font-size:20px;font-weight:600;line-height:1.45;margin:0;color:#1b3a5c;}
  section.cat{margin:24px 0 0;}
  .cat-head{
    display:flex;align-items:baseline;gap:10px;
    border-bottom:2px solid #2a5b8c;padding:0 0 8px;margin:0 0 4px;
  }
  .cat-head h2{font-size:19px;font-weight:600;color:#1b3a5c;margin:0;}
  .cat-head .count{font-size:13px;color:#71849a;}
  article{
    display:grid;grid-template-columns:28px 1fr;gap:10px;
    padding:14px 0 13px;border-bottom:1px solid #dde7f1;
  }
  article:last-child{border-bottom:none;}
  .no{
    width:26px;height:26px;line-height:26px;text-align:center;
    background:#eef4fa;color:#2a5b8c;
    font-size:13px;font-weight:600;border-radius:4px;font-variant-numeric:tabular-nums;
  }
  article h3{
    font-size:17px;font-weight:600;color:#1f2d3d;margin:1px 0 6px;line-height:1.5;
    overflow-wrap:anywhere;
  }
  article p{
    margin:0;font-size:16px;color:#43566b;line-height:1.75;text-align:left;
    overflow-wrap:anywhere;word-break:break-word;
  }
"""

PAGE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width={width}, initial-scale=1.0">
<title>mobile</title>
<style>{css}</style>
</head>
<body>
<div class="page">
  <header><h1>{title}</h1></header>
{section}
</div>
<script>
window.addEventListener('load', function(){{
  document.documentElement.setAttribute('data-h', Math.ceil(document.querySelector('.page').getBoundingClientRect().height));
}});
</script>
</body>
</html>
"""


def file_url(path):
    return "file:///" + str(Path(path).resolve()).replace("\\", "/")


def run(edge, args):
    return subprocess.run([edge] + args, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def png_size(path):
    import struct
    with open(path, "rb") as f:
        head = f.read(24)
    return struct.unpack(">II", head[16:24])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("report")
    ap.add_argument("--width", type=int, default=430)
    ap.add_argument("--scale", type=int, default=1)
    ap.add_argument("--out-dir", default=None)
    ap.add_argument("--edge", default=EDGE_DEFAULT)
    ap.add_argument("--split", action="store_true")
    a = ap.parse_args()

    report = Path(a.report)
    html = report.read_text(encoding="utf-8")
    title = re.search(r"<h1>(.*?)</h1>", html).group(1)
    sections = re.findall(r'<section class="cat">[\s\S]*?</section>', html)
    if not sections:
        print("未找到分类 section")
        return 1
    out_dir = Path(a.out_dir) if a.out_dir else report.parent
    tmp = out_dir / "_tmp_mobile"
    tmp.mkdir(parents=True, exist_ok=True)
    edge = a.edge
    outputs = []

    common = ["--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
              f"--force-device-scale-factor={a.scale}", "--virtual-time-budget=2000"]

    if a.split:
        parts = [(f"_{i:02d}_{re.search(r'<h2>(.*?)</h2>', s).group(1)}", s,
                  re.search(r"<h2>(.*?)</h2>", s).group(1))
                 for i, s in enumerate(sections, 1)]
    else:
        parts = [("", "\n".join(sections), "全部分类")]

    for i, (suffix, section, name) in enumerate(parts, 1):
        page = tmp / f"part{i:02d}.html"
        page.write_text(PAGE.format(width=a.width,
                                    css=MOBILE_CSS.replace("{width}", str(a.width)),
                                    title=title, section=section), encoding="utf-8")
        url = file_url(page)
        dumped = run(edge, common + [f"--window-size={a.width},1000", "--dump-dom", url]).stdout
        m = re.search(r'data-h="(\d+)"', dumped)
        if not m:
            print(f"第 {i} 张 {name}: 未能测得高度")
            return 1
        h = int(m.group(1)) + 8
        out = out_dir / f"{report.stem}_手机{suffix}.png"
        run(edge, common + [f"--window-size={a.width},{h}", f"--screenshot={out}", url])
        if not out.exists():
            print(f"第 {i} 张 {name}: 截图失败")
            return 1
        w, ph = png_size(out)
        outputs.append(out)
        print(f"{out.name}  {w}x{ph}")

    for f in tmp.iterdir():
        f.unlink()
    tmp.rmdir()
    print(f"\n完成 {len(outputs)} 张，宽度 {a.width}（物理 {a.width * a.scale}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
