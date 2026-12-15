#!/bin/sh
# 把本 skill 打包成 lyric-vj-video.skill（zip，SKILL.md 在 lyric-vj-video/ 里），
# 需要在 Claude 里装一个不依赖 GitHub 的完整版时使用。不包含 知识库/ 和 歌曲/。
# 用法：sh skills/lyric-vj-video/scripts/pack_skill.sh [输出目录]
set -e
here=$(cd "$(dirname "$0")/.." && pwd)
out=$(cd "${1:-.}" && pwd)/lyric-vj-video.skill
cd "$(dirname "$here")" && rm -f "$out"
zip -qr "$out" lyric-vj-video -x '*/__pycache__/*' '*.pyc'
echo "$out"
