#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""build_reference.py — 从清洗后的课程文本构建 skill 的 references/ 知识库

用法:
    python build_reference.py --source <课程文本MD目录> --out <skill目录>

产出:
    references/00-总目录.md        全部讲次的目录表
    references/01-工具速查表.md     每讲的一句话核心定义（AI 快速定位用）
    references/lectures/NNN-工具名.md   每讲全文

幂等：可重复运行，lectures/ 会被重建。
"""
from __future__ import annotations
import argparse
import os
import re
import shutil
import sys

if sys.platform == 'win32':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
        sys.stderr.reconfigure(encoding='utf-8')
    except Exception:
        pass

ILLEGAL = re.compile(r'[<>:"/\\|?*\x00-\x1f]')

# 定义语境强信号
STRONG_DEF = re.compile(r'(所谓|严格定义|定义是|这个思维工具|这一讲的?工具|本讲的?工具|'
                        r'这个工具(叫|说的是|是)|这个概念的?(要害|核心|关键))')
IS_VERB = re.compile(r'(是|说的是|指的是|意味着|代表|定义为|意思是|要求|主张|告诉我们)')
BAD_START = re.compile(r'^(想象|假如|如果说|我以前|中国有句话|咱们来|让我们|举个|比如|'
                       r'有这么|先说|你可能|也许|当年|记得|有一次|曾经|这一讲说|这一讲我们|'
                       r'这一讲咱们|咱们这一讲|这一讲的?工具叫|这个工具叫|前面|上一讲|下一讲|'
                       r'下面|接下来|而且|但是|不过|所以|设想|试想|假设|不妨|再比如|'
                       r'我们说|这一讲我|我收到)')
PRON_START = re.compile(r'^(我|你|他|她|我们|你们|它|它们)')
# 句子以「命名」收尾（这一讲的工具叫「X」。）→ 是引入句不是定义句
NAMING_TAIL = re.compile(r'(叫|叫做|称为|称作|命名)[「『]?[^。！？]{0,20}[」』]?\s*[。！？]?$')


def clean_sentence(s: str) -> str:
    """清理 markdown 与引用标记，保留中英文之间的单个空格。"""
    s = re.sub(r'\[\d+\]', '', s)
    s = s.replace('*', '').replace('`', '')
    s = re.sub(r'[ \t　]+', ' ', s)
    s = re.sub(r'\s*\n\s*', '', s)
    return s.strip()


def _preprocess(body: str) -> str:
    """去掉 H1、引用块（诗/来源）、注释行、列表项，保留正文段落。"""
    p = re.sub(r'^#\s+.*$', '', body, count=1, flags=re.M)
    p = re.sub(r'^>.*$', '', p, flags=re.M)
    p = re.sub(r'^\[\d+\].*$', '', p, flags=re.M)
    p = re.sub(r'^[-*]\s.*$', '', p, flags=re.M)
    p = re.sub(r'^注释\s*$', '', p, flags=re.M)
    return p.replace('✵', '\n')


def extract_gist(body: str, title: str) -> str:
    """用分句评分挑出最像「定义」的一句话；无候选时回落到正文首句。"""
    tool = tool_name(title)
    plain = _preprocess(body)
    tool_alt = tool[:2] if len(tool) >= 2 else tool
    t = re.escape(tool)

    # 高置信定义句式（命中即 +8）
    HIGH_CONF = [
        rf'^「{t}」[^。！？]{{0,10}}(是|说的是|指的是|就是)',
        rf'^{t}[^。！？]{{0,12}}(是|说的是|指的是|就是|意思是)',
        rf'所谓[「『]?{t}[^。！？]{{0,15}}(是|就是|指的是|说的是)',
        rf'{t}的?(严格)?定义(是|为)',
        rf'{t}的?(要害|核心|关键|本质|精髓)[^。！？]{{0,6}}(是|在于)',
        rf'^(这个|这一讲的?|本讲的?)思维工具[^。！？]{{0,10}}(是|说的是|指的是)',
    ]
    high = [re.compile(p) for p in HIGH_CONF]

    # 工具名首次出现处最可能是下定义的地方
    first_pos = plain.find(tool)
    # 常用词（出现次数多）需要更强的证据才算定义句
    freq = plain.count(tool)
    common_word = freq >= 8

    cands = []
    paras = [x.strip() for x in plain.split('\n') if len(x.strip()) >= 15]
    offset = 0
    para_offsets = []
    for p in paras:
        para_offsets.append(plain.find(p, offset))
        offset = (para_offsets[-1] if para_offsets[-1] >= 0 else offset) + len(p)

    for pi, para in enumerate(paras):
        base = para_offsets[pi] if para_offsets[pi] >= 0 else 0
        for si, sent in enumerate(re.split(r'(?<=[。！？])', para)):
            s = clean_sentence(sent)
            if not s or not (20 <= len(s) <= 130):
                continue
            score = 0.0
            has_tool = tool in s
            if has_tool:
                score += 3
                tp = s.find(tool)
                if tp <= max(4, len(s) * 0.25):
                    score += 2
                # 工具名被汉字紧贴包围 → 可能只是某个词的一部分（如「低能动性」里的「能动」）
                before = s[tp - 1] if tp > 0 else ''
                after = s[tp + len(tool):tp + len(tool) + 1]
                if re.match(r'[\u4e00-\u9fff]', before or ' ') and re.match(r'[\u4e00-\u9fff]', after or ' '):
                    score -= 3
            elif tool_alt and tool_alt in s:
                score += 0.5
                score -= 5                      # 只有模糊匹配：基本不是讲本工具
            else:
                score -= 8                      # 完全不含工具名：几乎一定不是定义句
            if any(p_.search(s) for p_ in high):
                score += 8
            elif common_word and has_tool:
                score -= 2                      # 常用词：需要更强证据
            if STRONG_DEF.search(s):
                score += 2
            if IS_VERB.search(s):
                score += 2
            else:
                score -= 3
            if s.startswith('「'):
                score += 1
            if BAD_START.match(s):
                score -= 5
            if PRON_START.match(s) and not has_tool:
                score -= 2
            if NAMING_TAIL.search(s):
                score -= 4
            if re.search(r'[?？]$', s):
                score -= 3
            # 靠近工具名首次出现处 → 加权
            if first_pos >= 0:
                s_pos = plain.find(s[:12], max(0, base))
                if s_pos >= 0 and abs(s_pos - first_pos) <= 120:
                    score += 3
            score += max(0.0, 2.5 - pi * 0.35)
            score += max(0.0, 0.6 - si * 0.2)
            cands.append((score, pi, si, s))

    if cands:
        cands.sort(key=lambda x: (-x[0], x[1], x[2]))
        best = cands[0][3]
        return best if best.endswith(('。', '！', '？')) else best + '。'

    for para in paras:
        for sent in re.split(r'(?<=[。！？])', para):
            s = clean_sentence(sent)
            if 25 <= len(s) <= 120:
                return s
    for para in paras:
        s = clean_sentence(para)
        if s:
            return s[:110]
    return ''


def read(path: str) -> str:
    with open(path, encoding='utf-8') as f:
        return f.read()


def write(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def parse_frontmatter(raw: str):
    """返回 (dict, body)。解析失败返回 ({}, raw)。"""
    lines = raw.split('\n')
    if not lines or lines[0].strip() != '---':
        return {}, raw
    try:
        end = lines.index('---', 1)
    except ValueError:
        return {}, raw
    fm = {}
    for ln in lines[1:end]:
        if ':' in ln:
            k, v = ln.split(':', 1)
            fm[k.strip()] = v.strip().strip('"')
    return fm, '\n'.join(lines[end + 1:])


def tool_name(title: str) -> str:
    """取标题冒号前作为工具名；无冒号则取整标题。"""
    name = title.split('：', 1)[0].strip()
    if not name:
        name = title.strip()
    return ILLEGAL.sub('_', name)[:40]


def main() -> int:
    ap = argparse.ArgumentParser(description='构建现代思维工具 skill 的 references')
    ap.add_argument('--source', required=True, help='清洗后的课程文本目录（含 第XXX讲-*.md）')
    ap.add_argument('--out', required=True, help='skill 根目录')
    ap.add_argument('--ops', default='', help='运营物料目录（可选，一并收录）')
    args = ap.parse_args()

    src = os.path.abspath(args.source)
    out = os.path.abspath(args.out)
    if not os.path.isdir(src):
        print(f'ERROR: 源目录不存在: {src}', file=sys.stderr)
        return 2

    # 1. 收集所有讲次文件
    items = []
    for folder in [src] + ([os.path.abspath(args.ops)] if args.ops else []):
        if not os.path.isdir(folder):
            continue
        for f in sorted(os.listdir(folder)):
            m = re.match(r'^第(\d{3})讲-(.+)\.md$', f)
            if not m:
                continue
            ep = int(m.group(1))
            raw = read(os.path.join(folder, f))
            fm, body = parse_frontmatter(raw)
            title = fm.get('title') or m.group(2)
            items.append({
                'ep': ep,
                'title': title,
                'date': fm.get('date', ''),
                'duration': fm.get('duration', ''),
                'tool': tool_name(title),
                'body': body,
                'raw': raw,
                'src_file': f,
            })
    items.sort(key=lambda x: x['ep'])
    if not items:
        print('ERROR: 源目录中没有找到 第XXX讲-*.md 文件', file=sys.stderr)
        return 2

    # 2. 重建 lectures/
    lec_dir = os.path.join(out, 'references', 'lectures')
    if os.path.isdir(lec_dir):
        shutil.rmtree(lec_dir)
    os.makedirs(lec_dir, exist_ok=True)

    for it in items:
        fn = f"{it['ep']:03d}-{it['tool']}.md"
        it['lecture_file'] = fn
        extra = f"tool: \"{it['tool']}\"\n"
        lines = it['raw'].split('\n')
        if lines and lines[0].strip() == '---':
            end = lines.index('---', 1)
            fm_lines = [l for l in lines[1:end] if not l.startswith('tool:')]
            ins = next((i for i, l in enumerate(fm_lines) if l.startswith('course:')), len(fm_lines))
            fm_lines.insert(ins + 1, f'tool: "{it["tool"]}"')
            new = '\n'.join(['---'] + fm_lines + lines[end:])
        else:
            new = it['raw']
        write(os.path.join(lec_dir, fn), new)

    # 3. 一句话核心
    for it in items:
        it['gist'] = extract_gist(it['body'], it['title'])

    # 4. 总目录
    def kind(t: str) -> str:
        if t.startswith('发刊词'):
            return '发刊词'
        if t.startswith('问答'):
            return '问答'
        if t.startswith('特别放送'):
            return '放送'
        if '请假条' in t:
            return '运营'
        return '正讲'

    toc = ['# 讲次总目录', '',
           f'共 {len(items)} 篇。全文见 `lectures/` 目录，文件名为 `讲次编号-工具名.md`。', '',
           '| 讲次 | 日期 | 类型 | 标题 | 时长 | 全文 |', '|:---:| --- |:---:| --- |:---:| --- |']
    for it in items:
        toc.append(
            f"| {it['ep']:03d} | {it['date']} | {kind(it['title'])} | {it['title']} "
            f"| {it['duration'] or '—'} | [lectures/{it['lecture_file']}](lectures/{it['lecture_file']}) |"
        )
    write(os.path.join(out, 'references', '00-总目录.md'), '\n'.join(toc) + '\n')

    # 5. 工具速查表
    idx = ['# 工具速查表', '',
           f'共 {len(items)} 条。按讲次排列。「一句话核心」摘自该讲正文，用于快速判断该用哪个工具。',
           '要展开完整论证、例子与文献，用 `search.py` 或按路径读取 `lectures/` 下的全文。', '',
           '| 讲次 | 工具 | 一句话核心 | 全文 |', '|:---:| --- | --- | --- |']
    for it in items:
        gist = it['gist'].replace('|', '\\|')
        idx.append(f"| {it['ep']:03d} | **{it['tool']}** | {gist} | [→](lectures/{it['lecture_file']}) |")
    write(os.path.join(out, 'references', '01-工具速查表.md'), '\n'.join(idx) + '\n')

    # 6. 统计
    n_gist = sum(1 for it in items if it['gist'])
    print(f'OK  讲次 {len(items)} 篇 -> {lec_dir}')
    print(f'OK  总目录 + 工具速查表 已生成（一句话核心覆盖 {n_gist}/{len(items)}）')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
