#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""search.py — 《现代思维工具100讲》本地知识库检索

零第三方依赖，Python 3.8+ 可直接运行。默认在 skill 自带的 references/lectures/ 里检索。

用法:
    python search.py 复利                     # 关键词检索
    python search.py 决策 不确定性            # 多关键词（AND）
    python search.py --tool 凯利公式          # 按工具名定位
    python search.py --show 035               # 输出第 35 讲全文
    python search.py --list                   # 列出全部讲次
    python search.py --list --type 正讲       # 只看正讲
    python search.py --stats                  # 统计信息
    python search.py --random                 # 随机一讲

常用选项:
    -n, --limit N      结果条数上限（默认 10）
    -c, --context N    上下文字符数（默认 70）
    --json             以 JSON 输出，便于程序消费
    --no-gist          不显示一句话核心
"""
from __future__ import annotations

import argparse
import json
import os
import random
import re
import sys

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.dirname(HERE)
LECT_DIR = os.path.join(SKILL_ROOT, 'references', 'lectures')


class Lecture:
    __slots__ = ('ep', 'tool', 'title', 'date', 'duration', 'path', '_raw', '_body')

    def __init__(self, path: str):
        self.path = path
        m = re.match(r'^(\d{3})-(.+)\.md$', os.path.basename(path))
        self.ep = int(m.group(1)) if m else 0
        self.tool = m.group(2) if m else os.path.basename(path)
        with open(path, encoding='utf-8') as f:
            self._raw = f.read()
        fm, body = {}, self._raw
        lines = self._raw.split('\n')
        if lines and lines[0].strip() == '---':
            try:
                end = lines.index('---', 1)
                for ln in lines[1:end]:
                    if ':' in ln:
                        k, v = ln.split(':', 1)
                        fm[k.strip()] = v.strip().strip('"')
                body = '\n'.join(lines[end + 1:])
            except ValueError:
                pass
        self._body = body
        self.title = fm.get('title', self.tool)
        self.date = fm.get('date', '')
        self.duration = fm.get('duration', '')

    @property
    def body(self) -> str:
        return self._body

    def kind(self) -> str:
        t = self.title
        # 引流 / 活动类先判定，避免被「特别放送」前缀吃掉
        if re.search(r'(来领取|请假条|挑战赛)', t):
            return '运营'
        if t.startswith('发刊词'):
            return '发刊词'
        if t.startswith('问答'):
            return '问答'
        if t.startswith('特别放送'):
            return '放送'
        return '正讲'

    def to_dict(self) -> dict:
        return {
            'episode': self.ep,
            'tool': self.tool,
            'title': self.title,
            'date': self.date,
            'duration': self.duration,
            'kind': self.kind(),
            'path': os.path.relpath(self.path, SKILL_ROOT).replace('\\', '/'),
        }


def load_all() -> list:
    if not os.path.isdir(LECT_DIR):
        print(f'ERROR: 未找到讲次目录: {LECT_DIR}', file=sys.stderr)
        print('请先运行 scripts/build_reference.py 生成 references/', file=sys.stderr)
        return []
    out = []
    for f in sorted(os.listdir(LECT_DIR)):
        if f.endswith('.md'):
            out.append(Lecture(os.path.join(LECT_DIR, f)))
    out.sort(key=lambda x: x.ep)
    return out


def snippet(text: str, kw: str, width: int) -> str:
    """取关键词周围的一段文本，去掉换行与 markdown 标记。"""
    i = text.find(kw)
    if i < 0:
        i = 0
    a = max(0, i - width // 2)
    b = min(len(text), i + len(kw) + width // 2)
    s = text[a:b].replace('\n', ' ').replace('*', '').replace('`', '')
    s = re.sub(r'\s+', ' ', s).strip()
    if a > 0:
        s = '…' + s
    if b < len(text):
        s = s + '…'
    return s


def score(lec: Lecture, terms: list) -> tuple:
    """返回 (总分, 命中词数, 片段列表)。标题/工具名命中权重更高。"""
    total, hits, snips = 0, 0, []
    body_low = lec.body
    for kw in terms:
        n_body = body_low.count(kw)
        n_title = lec.title.count(kw)
        n_tool = lec.tool.count(kw)
        if n_body or n_title or n_tool:
            hits += 1
            total += n_title * 12 + n_tool * 10 + n_body
            snips.append(snippet(body_low, kw, 90))
    return total, hits, snips


def main() -> int:
    ap = argparse.ArgumentParser(
        description='《现代思维工具100讲》检索',
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('query', nargs='*', help='检索关键词（空格分隔，AND 关系）')
    ap.add_argument('--tool', help='按工具名精确/模糊定位')
    ap.add_argument('--show', help='输出指定讲次全文，如 035')
    ap.add_argument('--list', action='store_true', help='列出全部讲次')
    ap.add_argument('--type', help='配合 --list 过滤类型：正讲/问答/发刊词/放送/运营')
    ap.add_argument('--stats', action='store_true', help='输出统计信息')
    ap.add_argument('--random', action='store_true', help='随机取一讲')
    ap.add_argument('-n', '--limit', type=int, default=10, help='结果条数上限')
    ap.add_argument('-c', '--context', type=int, default=70, help='片段上下文字符数')
    ap.add_argument('--json', action='store_true', help='JSON 输出')
    ap.add_argument('--no-gist', action='store_true', help='不显示一句话核心')
    args = ap.parse_args()

    lecs = load_all()
    if not lecs:
        return 2

    # ---- 分支：统计 ----
    if args.stats:
        kinds = {}
        chars = 0
        for l in lecs:
            kinds[l.kind()] = kinds.get(l.kind(), 0) + 1
            chars += len(re.sub(r'\s', '', l.body))
        data = {'total': len(lecs), 'kinds': kinds, 'chars': chars,
                'range': [lecs[0].ep, lecs[-1].ep],
                'date_range': [lecs[0].date, lecs[-1].date]}
        print(json.dumps(data, ensure_ascii=False, indent=2) if args.json else
              f"共 {len(lecs)} 讲，编号 {lecs[0].ep:03d}-{lecs[-1].ep:03d}，"
              f"日期 {lecs[0].date} → {lecs[-1].date}\n"
              + '，'.join(f'{k} {v}' for k, v in kinds.items())
              + f"\n正文总计 {chars:,} 字")
        return 0

    # ---- 分支：列出 ----
    if args.list:
        rows = [l for l in lecs if not args.type or l.kind() == args.type]
        if args.json:
            print(json.dumps([l.to_dict() for l in rows], ensure_ascii=False, indent=1))
        else:
            for l in rows:
                print(f"{l.ep:03d}  [{l.kind():<3}] {l.title}  ({l.date}, {l.duration or '—'})")
            print(f"\n共 {len(rows)} 条")
        return 0

    # ---- 分支：随机 ----
    if args.random:
        l = random.choice(lecs)
        if args.json:
            print(json.dumps(l.to_dict(), ensure_ascii=False, indent=1))
        else:
            print(f"第 {l.ep:03d} 讲 · {l.title}（{l.date}）\n")
            print(l.body.strip())
        return 0

    # ---- 分支：显示单讲 ----
    if args.show:
        key = args.show.strip().lstrip('0') or '0'
        for l in lecs:
            if str(l.ep) == key or f'{l.ep:03d}' == args.show:
                if args.json:
                    print(json.dumps({**l.to_dict(), 'content': l.body}, ensure_ascii=False, indent=1))
                else:
                    print(l.body.strip())
                return 0
        print(f'ERROR: 未找到讲次 {args.show}', file=sys.stderr)
        return 1

    # ---- 分支：工具名定位 ----
    if args.tool:
        kw = args.tool.strip()
        rows = [l for l in lecs if kw in l.tool or kw in l.title]
        if not rows:
            print(f'未找到工具「{kw}」，试试模糊检索：python search.py {kw}', file=sys.stderr)
            return 1
        if args.json:
            print(json.dumps([l.to_dict() for l in rows], ensure_ascii=False, indent=1))
        else:
            for l in rows:
                print(f"第 {l.ep:03d} 讲 · {l.title}  [lectures/{os.path.basename(l.path)}]")
                if not args.no_gist:
                    print(f"  全文路径: references/lectures/{os.path.basename(l.path)}")
        return 0

    # ---- 分支：关键词检索 ----
    if not args.query:
        ap.print_help()
        return 1

    terms = [q for q in args.query if q.strip()]
    ranked = []
    for l in lecs:
        s, hits, snips = score(l, terms)
        if hits == len(terms) and s > 0:
            ranked.append((s, l, snips))
    ranked.sort(key=lambda x: (-x[0], x[1].ep))

    if not ranked:
        print(f'未找到同时包含 {"、".join(terms)} 的讲次。')
        print('提示：可用 --list 浏览全部，或减少关键词。')
        return 1

    rows = ranked[:args.limit]
    if args.json:
        print(json.dumps([{**l.to_dict(), 'score': s} for s, l, _ in rows],
                         ensure_ascii=False, indent=1))
        return 0

    print(f'命中 {len(ranked)} 讲，显示前 {len(rows)} 条（关键词：{"、".join(terms)}）\n')
    for s, l, snips in rows:
        head = f"第 {l.ep:03d} 讲 · {l.title}"
        print(f"── {head}  ({l.date}, {l.duration or '—'}, 得分 {s})")
        print(f"   路径: references/lectures/{os.path.basename(l.path)}")
        for sn in snips[:2]:
            print(f"   › {sn[:args.context + 20]}")
        print()
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
