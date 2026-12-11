#!/usr/bin/env python3
"""校验 AI观察周报 HTML 是否符合同一套规则。

用法: python check_report.py <path/to/report.html>
退出码 0 = 全部通过；1 = 存在偏差（逐条打印）。
"""
import re
import sys
from pathlib import Path

ORDER = ["腾讯AI", "腾讯AI游戏产品", "腾讯AI产品", "AI游戏产品", "AI产品", "AI模型"]
FORBIDDEN = ["brief", "dist", "footer", "flag", "sec-label", "idx",
             'class="src"', 'class="meta"']
AVG_MIN, AVG_MAX, HARD_MAX = 150, 210, 260


def check(path):
    s = Path(path).read_text(encoding="utf-8")
    problems = []

    cats = re.findall(r"<h2>(.*?)</h2>", s)
    counts = [int(x) for x in re.findall(r'<span class="count">(\d+)', s)]
    nos = re.findall(r'<div class="no">(\d+)</div>', s)
    articles = s.count("<article>")
    titles = re.findall(r"<h3>(.*?)</h3>", s)
    paras = re.findall(r"<article>[\s\S]*?<p>(.*?)</p>", s)

    # 分类：顺序用词、无内容不显示
    if cats != [c for c in ORDER if c in cats]:
        problems.append(f"分类顺序或用词不符: {cats}")
    for c in cats:
        if c not in ORDER:
            problems.append(f"自造分类: {c}")
    sections = re.split(r"<h2>.*?</h2>", s)[1:]
    per = [seg.count('<div class="no">') for seg in sections]
    if per != counts or sum(counts) != articles:
        problems.append(f"节条数{per} / 标注{counts} / 文章数{articles} 不一致")
    if 0 in per:
        problems.append("存在无内容的分类仍显示")

    # 编号与条目结构
    expected = [f"{i:02d}" for i in range(1, articles + 1)]
    if nos != expected:
        problems.append(f"编号不连续: {nos}")
    if not (articles == len(titles) == len(paras)):
        problems.append(f"article/h3/概括 数量不齐: {articles}/{len(titles)}/{len(paras)}")

    # 禁列模块
    for key in FORBIDDEN:
        if key in s:
            problems.append(f"存在禁列内容: {key}")
    if "truncated]" in s:
        problems.append("存在 Read 截断残留")

    # 概括长度
    avg = round(sum(len(x) for x in paras) / len(paras)) if paras else 0
    longest = max((len(x) for x in paras), default=0)
    if avg and not (AVG_MIN <= avg <= AVG_MAX):
        problems.append(f"概括均长 {avg} 超出 {AVG_MIN}-{AVG_MAX}")
    if longest > HARD_MAX:
        problems.append(f"最长概括 {longest} 超过 {HARD_MAX}")

    print(f"分类: {cats}")
    print(f"计数: {counts} 合计 {sum(counts)}；编号 {nos[0] if nos else '-'}–{nos[-1] if nos else '-'}")
    print(f"条目: {articles} 条；概括均长 {avg}，最长 {longest}")
    print(f"禁列模块: {'全部不存在' if not any(p.startswith('存在禁列') for p in problems) else '存在'}")
    if problems:
        print("\n偏差:")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("\n通过")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("用法: python check_report.py <path/to/report.html>")
        sys.exit(1)
    sys.exit(check(sys.argv[1]))
