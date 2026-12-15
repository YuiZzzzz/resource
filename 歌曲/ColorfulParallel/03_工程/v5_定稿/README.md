# COLORFUL PARALLEL（カラフルパラレル）歌词 VJ · v5 定稿

成片：`视频/ColorfulParallel/ColorfulParallel_完整版v5_{伴奏,中文导唱核对}.mp4`（1920×1080 30fps，218.6s）

## 目录
- `src/template.html` 全部动画（Canvas 单文件，`window.renderAt(t)` 无状态渲染）
- `src/song.json` 歌词、逐字时间、罗马音/英文、每句的动效模式、场景分段
- `src/build.py` 把字体、song.json、`src/a/` 里的马卡龙 logo/祭典 PNG 注入，生成 `render.html`
- `src/tint.py` 把原 logo 处理成马卡龙配色（输出到 `src/a/`）
- `scripts/` 对时与渲染：`asr.py`（SenseVoice 识别导唱）→ `align_asr.py`/`fill.py` 对齐歌词 → `mksong2.py` 生成 song.json；`render.py` 用 Playwright 逐帧渲染；`sheet.py` 拼抽帧检查图
- `data/` 识别结果、罗马音、英文、歌词原文

## 重新渲染
```
python3 src/build.py                       # 生成 render.html（脚本里的路径按需改）
U="file://$PWD/render.html?render"
python3 scripts/render.py $U 0 55 30 f0.mp4 &   # 4 段并行
python3 scripts/render.py $U 55 110 30 f1.mp4 &
python3 scripts/render.py $U 110 165 30 f2.mp4 &
python3 scripts/render.py $U 165 218.6 30 f3.mp4 & wait
ffmpeg -f concat -i list.txt -c copy full.mp4
# 伴奏版：-i inst.mp3；导唱核对版：-ss 0.343 -i demo.m4a（导唱比伴奏晚 0.343s）
ffmpeg -i full.mp4 -i inst.mp3 -map 0:v -map 1:a -c:v libx264 -b:v 3300k -c:a aac -af afade=t=out:st=215.6:d=3 -shortest out.mp4
```
字体：抖音美好体 Douyin Sans、猫啃珠圆体（npm @chinese-fonts），均可免费商用。
