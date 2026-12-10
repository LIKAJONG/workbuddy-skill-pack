#!/usr/bin/env bash
set -euo pipefail

here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
src="$here/skills"
[ -d "$src" ] || { echo "找不到 skills 目录: $src" >&2; exit 1; }

dest="$HOME/.workbuddy/skills"
mkdir -p "$dest"
stamp="$(date +%Y%m%d-%H%M%S)"
count=0

for dir in "$src"/*/; do
  name="$(basename "$dir")"
  target="$dest/$name"
  if [ -e "$target" ]; then
    mv "$target" "$dest/${name}.bak-$stamp"
    echo "[备份] $name -> ${name}.bak-$stamp"
  fi
  cp -R "$dir" "$target"
  echo "[安装] $name"
  count=$((count + 1))
done

echo
echo "完成：$count 个 skill 已安装到 $dest"
echo "请重启 WorkBuddy 会话以加载新技能。"
