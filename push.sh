#!/bin/bash
# 매일 .queue에서 문제 하나를 꺼내 레벨 폴더로 옮기고 GitHub에 푸쉬한다.
export PATH="/opt/local/bin:/usr/local/bin:/opt/homebrew/bin:/usr/bin:/bin"
cd "$(dirname "$0")" || exit 1

next=$(ls .queue/*.py 2>/dev/null | sort | head -1)
if [ -z "$next" ]; then
  echo "$(date '+%F %T') 큐가 비었음: .queue에 문제를 더 넣어 주세요"
  exit 0
fi

name=$(basename "$next" .py)          # 003_lv3_미로_최단거리_BFS
level=$(echo "$name" | cut -d_ -f2)   # lv3
title=$(echo "$name" | cut -d_ -f3-)  # 미로_최단거리_BFS
today=$(date +%F)

# 풀이가 실제로 도는지 확인하고 실패하면 올리지 않는다
if ! python3 -I "$next" >/dev/null 2>&1; then
  echo "$today 실행 실패로 건너뜀: $next"
  exit 1
fi

mkdir -p "$level"
dest="$level/${today}_${title}.py"
mv "$next" "$dest"
git add "$dest"
git commit -q -m "$today [${level/lv/Lv}] ${title//_/ }"
git push -q origin main && echo "$today 푸쉬 완료: $dest"
