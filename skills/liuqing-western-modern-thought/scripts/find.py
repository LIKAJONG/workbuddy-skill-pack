#!/usr/bin/env python3
"""检索刘擎《西方现代思想》语料（references/corpus/*.md）。

用法:
  python find.py 祛魅                  # 按关键词检索，输出排序后的课时与上下文
  python find.py 祛魅 铁笼              # 多关键词，按命中总和排序
  python find.py 祛魅 --top 5 --ctx 2  # 只看前 5 篇，每处 2 行上下文
  python find.py --id 04               # 打印序号 04 的全文
  python find.py --id 04 --head 40     # 只打印前 40 行
  python find.py --list                # 列出全部 73 篇
  python find.py --grep "自由.*负担"    # 正则检索

输出为纯文本，可直接作为定位依据；随后用 Read 打开命中文件精读。
"""
import argparse
import re
import sys
from pathlib import Path

CORPUS = Path(__file__).resolve().parent.parent / "references" / "corpus"
DIGEST = "73"  # 延伸阅读合集，命中数偏高，排序时降权


def setup_stdout() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def load() -> list[tuple[str, str]]:
    if not CORPUS.is_dir():
        sys.exit(f"语料目录不存在: {CORPUS}")
    files = sorted(CORPUS.glob("*.md"))
    if not files:
        sys.exit(f"语料目录为空: {CORPUS}")
    return [(p.name, p.read_text(encoding="utf-8", errors="replace")) for p in files]


def lesson_no(name: str) -> str:
    return name.split("_", 1)[0]


def score(name: str, count: int) -> float:
    return count * (0.25 if lesson_no(name) == DIGEST else 1.0)


def snippets(text: str, pattern: re.Pattern, ctx: int, limit: int) -> list[str]:
    lines = text.splitlines()
    out, shown = [], 0
    for i, line in enumerate(lines):
        if not pattern.search(line):
            continue
        lo, hi = max(0, i - ctx), min(len(lines), i + ctx + 1)
        block = [ln.strip() for ln in lines[lo:hi] if ln.strip()]
        out.append("    " + "\n    ".join(block))
        shown += 1
        if shown >= limit:
            break
    return out


def main() -> None:
    setup_stdout()
    ap = argparse.ArgumentParser(add_help=True, description="检索西方现代思想课程语料")
    ap.add_argument("keywords", nargs="*", help="检索关键词（空格分隔，多个时按命中总和排序）")
    ap.add_argument("--id", help="打印指定序号课时全文，如 04")
    ap.add_argument("--head", type=int, default=0, help="配合 --id，仅打印前 N 行")
    ap.add_argument("--list", action="store_true", help="列出全部课时")
    ap.add_argument("--grep", help="正则表达式检索")
    ap.add_argument("--top", type=int, default=8, help="最多返回篇数，默认 8")
    ap.add_argument("--ctx", type=int, default=1, help="每处命中的上下文行数，默认 1")
    ap.add_argument("--snip", type=int, default=3, help="每篇最多显示几处片段，默认 3")
    args = ap.parse_args()

    docs = load()

    if args.list:
        for name, text in docs:
            title = text.splitlines()[0].lstrip("# ").strip() if text else name
            print(f"{lesson_no(name)}\t{title}\t{len(text)} 字\t{name}")
        print(f"\n共 {len(docs)} 篇")
        return

    if args.id:
        key = args.id.zfill(2)
        hit = [d for d in docs if lesson_no(d[0]) == key]
        if not hit:
            sys.exit(f"未找到序号 {args.id}")
        name, text = hit[0]
        lines = text.splitlines()
        print(f"### {name}（{len(text)} 字）\n")
        print("\n".join(lines[: args.head] if args.head else lines))
        return

    pats = []
    if args.grep:
        pats.append(re.compile(args.grep))
    for kw in args.keywords:
        pats.append(re.compile(re.escape(kw)))
    if not pats:
        sys.exit("请给出关键词，或用 --id / --list / --grep。")

    combined = re.compile("|".join(p.pattern for p in pats))
    ranked = []
    for name, text in docs:
        per = [len(p.findall(text)) for p in pats]
        total = sum(per)
        if total:
            ranked.append((score(name, total), total, per, name, text))
    ranked.sort(key=lambda x: (-x[0], -x[1]))

    if not ranked:
        print(f"未命中: {' '.join(args.keywords) or args.grep}")
        print("提示: 换同义表述（如 祛魅→除魅、平庸之恶→恶的平庸性），或先 --list 浏览标题。")
        return

    print(f"命中 {len(ranked)} 篇，按相关度排序（关键词: {' '.join(args.keywords) or args.grep}）\n")
    for _, total, per, name, text in ranked[: args.top]:
        detail = "/".join(str(n) for n in per)
        print(f"## {name}   [{total} 次: {detail}]")
        for block in snippets(text, combined, args.ctx, args.snip):
            print(block)
        print()
    if len(ranked) > args.top:
        print(f"... 另有 {len(ranked) - args.top} 篇命中，加 --top 查看")


if __name__ == "__main__":
    main()
