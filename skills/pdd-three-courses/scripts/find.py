#!/usr/bin/env python3
"""在拼多多三课文稿内检索关键词，输出命中集数与上下文片段。

用法：
    python find.py 保本投产比
    python find.py "花费速率" --course 03 --width 120
"""
import argparse
import glob
import os
import re
import sys

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'references', 'transcripts')


def load(path):
    with open(path, encoding='utf-8', errors='ignore') as f:
        return f.read()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('keyword')
    ap.add_argument('--course', default='', help='按集号前缀过滤，如 01 / 02 / 03')
    ap.add_argument('--width', type=int, default=90, help='命中上下文宽度')
    ap.add_argument('--limit', type=int, default=40)
    a = ap.parse_args()

    files = sorted(glob.glob(os.path.join(BASE, '*.md')))
    if a.course:
        files = [f for f in files if os.path.basename(f).startswith(a.course)]
    if not files:
        print(f'未找到文稿：{BASE}')
        return 1

    hits = 0
    for f in files:
        txt = load(f)
        for m in re.finditer(re.escape(a.keyword), txt):
            s = max(0, m.start() - a.width)
            e = min(len(txt), m.end() + a.width)
            print(f'\n[{os.path.basename(f)}] …{txt[s:e].replace(chr(10), " ")}…')
            hits += 1
            if hits >= a.limit:
                print(f'\n已达上限 {a.limit} 条')
                return 0
    print(f'\n共命中 {hits} 条')
    return 0


if __name__ == '__main__':
    sys.exit(main())
