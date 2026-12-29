#!/bin/sh
# starter 문서와 skill을 프로젝트에 복사한다. 이미 있는 파일은 건드리지 않는다.
# 사용법: ./install.sh <프로젝트 폴더>
set -eu
[ $# -eq 1 ] && [ -d "$1" ] || { echo "사용법: ./install.sh <이미 있는 프로젝트 폴더>" >&2; exit 1; }
src=$(cd "$(dirname "$0")" && pwd)
dst=$(cd "$1" && pwd)

put() { # 원본 대상
  if [ -e "$dst/$2" ] || [ -L "$dst/$2" ]; then echo "건너뜀 (이미 있음): $2"; return; fi
  mkdir -p "$(dirname "$dst/$2")"
  cp -R "$1" "$dst/$2"
  echo "추가: $2"
}

(cd "$src/starter" && find . -type f ! -name .DS_Store | sed 's|^\./||' | sort) | while IFS= read -r f; do
  put "$src/starter/$f" "$f"
done
for d in "$src"/skills/*/; do
  [ -L "${d%/}" ] && continue # 옛 이름의 임시 링크는 건너뛴다
  s=$(basename "$d")
  put "$src/skills/$s" ".agents/skills/$s"
  if [ -e "$dst/.claude/skills/$s" ] || [ -L "$dst/.claude/skills/$s" ]; then
    echo "건너뜀 (이미 있음): .claude/skills/$s"
  else
    mkdir -p "$dst/.claude/skills"
    ln -s "../../.agents/skills/$s" "$dst/.claude/skills/$s"
    echo "추가: .claude/skills/$s (링크)"
  fi
done
