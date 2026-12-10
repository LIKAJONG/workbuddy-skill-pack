#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""selftest.py — modern-thinking-tools skill 自检

覆盖：目录结构、SKILL.md frontmatter、讲次完整性、正文质量、
速查表/总目录一致性、search.py 全部子命令。

用法:
    python scripts/selftest.py            # 常规自检
    python scripts/selftest.py --verbose  # 显示每条通过项

退出码 0 = 全部通过，1 = 有失败项。
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LECT = os.path.join(ROOT, 'references', 'lectures')
PY = sys.executable

RESULTS: list = []


def check(name: str, ok: bool, detail: str = '') -> bool:
    RESULTS.append((name, ok, detail))
    return ok


def run(args: list) -> tuple:
    """运行 search.py，返回 (returncode, stdout, stderr)"""
    p = subprocess.run([PY, os.path.join(HERE, 'search.py')] + args,
                       capture_output=True, text=True, encoding='utf-8',
                       errors='replace', cwd=ROOT)
    return p.returncode, p.stdout, p.stderr


def parse_fm(path: str) -> dict:
    with open(path, encoding='utf-8') as f:
        lines = f.read().split('\n')
    if not lines or lines[0].strip() != '---':
        return {}
    fm = {}
    for ln in lines[1:]:
        if ln.strip() == '---':
            break
        if ':' in ln:
            k, v = ln.split(':', 1)
            fm[k.strip()] = v.strip().strip('"')
    return fm


def main() -> int:
    verbose = '--verbose' in sys.argv

    # ---------- 1. 目录结构 ----------
    for rel, isdir in [('SKILL.md', False),
                       ('references', True),
                       ('references/lectures', True),
                       ('references/00-总目录.md', False),
                       ('references/01-工具速查表.md', False),
                       ('scripts', True),
                       ('scripts/search.py', False),
                       ('scripts/build_reference.py', False),
                       ('scripts/selftest.py', False)]:
        p = os.path.join(ROOT, rel)
        check(f'结构存在: {rel}', os.path.isdir(p) if isdir else os.path.isfile(p))

    # ---------- 2. SKILL.md frontmatter ----------
    fm = parse_fm(os.path.join(ROOT, 'SKILL.md'))
    check('SKILL.md 有 name', bool(fm.get('name')), fm.get('name', ''))
    check('SKILL.md 有 description', len(fm.get('description', '')) >= 40,
          f"{len(fm.get('description', ''))} 字符")
    check('SKILL.md 有 agent_created: true', fm.get('agent_created') == 'true')
    check('SKILL.md 正文字数合理', 200 <= len(open(os.path.join(ROOT, 'SKILL.md'), encoding='utf-8').read()) <= 8000)

    # ---------- 3. 讲次完整性 ----------
    files = sorted(f for f in os.listdir(LECT) if f.endswith('.md'))
    check('讲次文件数 = 124', len(files) == 124, f'实际 {len(files)}')

    eps = []
    bad_fm, short_body, bad_enc = [], [], []
    total_chars = 0
    for f in files:
        m = re.match(r'^(\d{3})-(.+)\.md$', f)
        if not m:
            bad_fm.append(f'{f}: 文件名不符合 NNN-工具名.md')
            continue
        eps.append(int(m.group(1)))
        p = os.path.join(LECT, f)
        try:
            raw = open(p, encoding='utf-8').read()
        except UnicodeDecodeError:
            bad_enc.append(f)
            continue
        d = parse_fm(p)
        for k in ('title', 'course', 'source', 'episode', 'date', 'tool'):
            if not d.get(k):
                bad_fm.append(f'{f}: 缺 {k}')
        if d.get('episode') != m.group(1):
            bad_fm.append(f'{f}: episode({d.get("episode")}) 与编号({m.group(1)}) 不符')
        body = raw.split('\n---\n', 1)[-1]
        n = len(re.sub(r'\s', '', body))
        total_chars += n
        if n < 200:
            short_body.append(f'{f}: {n} 字')

    check('讲次编号连续 1..124', sorted(eps) == list(range(1, 125)),
          f'缺 {sorted(set(range(1,125)) - set(eps))}' if sorted(eps) != list(range(1, 125)) else '')
    check('全部讲次 frontmatter 完整', not bad_fm, '; '.join(bad_fm[:5]))
    check('全部讲次正文 >= 200 字', not short_body, '; '.join(short_body[:5]))
    check('全部文件 UTF-8 可读', not bad_enc, '; '.join(bad_enc[:5]))
    check('正文总量 > 60 万字', total_chars > 600000, f'{total_chars:,} 字')

    # ---------- 4. 速查表 / 总目录 ----------
    gist_txt = open(os.path.join(ROOT, 'references', '01-工具速查表.md'), encoding='utf-8').read()
    toc_txt = open(os.path.join(ROOT, 'references', '00-总目录.md'), encoding='utf-8').read()
    g_rows = re.findall(r'^\|\s*(\d{3})\s*\|\s*\*\*(.+?)\*\*\s*\|\s*(.+?)\s*\|\s*\[→\]\((.+?)\)\s*\|',
                        gist_txt, re.M)
    t_rows = re.findall(r'^\|\s*(\d{3})\s*\|', toc_txt, re.M)
    check('速查表条目 = 124', len(g_rows) == 124, f'实际 {len(g_rows)}')
    check('总目录条目 = 124', len(t_rows) == 124, f'实际 {len(t_rows)}')
    no_gist = [r[0] for r in g_rows if len(r[2].strip()) < 8]
    check('速查表每条都有一句话核心', not no_gist, f'缺: {no_gist[:5]}')
    missing_link = [r[3] for r in g_rows
                    if not os.path.exists(os.path.join(ROOT, 'references', *r[3].split('/')))]
    check('速查表链接文件均存在', not missing_link, f'失效: {missing_link[:3]}')

    # ---------- 5. search.py 子命令 ----------
    cases = [
        ('--stats', 0, '共 124 讲'),
        ('--list', 0, '共 124 条'),
        ('--list --type 正讲', 0, '共 100 条'),
        ('--list --type 问答', 0, '共 19 条'),
        ('--random', 0, ''),
        ('--show 035', 0, ''),
        ('--show 1', 0, ''),
        ('--tool 凯利公式', 0, '凯利公式'),
        ('--limit 3 复利', 0, '命中'),
        ('--limit 2 决策 不确定性', 0, '命中'),
        ('--stats --json', 0, '"total": 124'),
        ('--list --json', 0, '"episode"'),
        ('--limit 2 复利 --json', 0, '"score"'),
    ]
    for args, want_rc, want_txt in cases:
        rc, out, err = run(args.split())
        ok = rc == want_rc and (not want_txt or want_txt in out)
        check(f'search.py {args}', ok, f'rc={rc} {err.strip()[:60] if not ok else ""}')

    # 没结果时应优雅退出
    rc, out, err = run(['zzz不存在的词zzz'])
    check('search.py 无结果时优雅提示', rc in (0, 1) and ('未找到' in out or '没有' in out),
          f'rc={rc}')

    # ---------- 6. build_reference.py 可用性 ----------
    rc = subprocess.run([PY, os.path.join(HERE, 'build_reference.py'), '--help'],
                        capture_output=True, text=True, encoding='utf-8', errors='replace')
    check('build_reference.py --help 可运行', rc.returncode == 0)

    # ---------- 汇总 ----------
    passed = sum(1 for _, ok, _ in RESULTS if ok)
    failed = [(n, d) for n, ok, d in RESULTS if not ok]
    if verbose:
        for n, ok, d in RESULTS:
            print(f"  [{'PASS' if ok else 'FAIL'}] {n}" + (f'  — {d}' if d else ''))
    print(f"\n自检结果: {passed}/{len(RESULTS)} 通过")
    if failed:
        print(f"\n失败 {len(failed)} 项:")
        for n, d in failed:
            print(f"  ✗ {n}" + (f'  — {d}' if d else ''))
        return 1
    print("全部通过 ✅")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
