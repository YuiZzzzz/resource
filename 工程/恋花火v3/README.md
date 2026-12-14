# 恋花火 v3 工程（定稿）

成片：`视频/完整版v3/`（伴奏版、中文demo核对版）

## 目录
- `src/template.html`：主工程（单文件 HTML/Canvas）。logo 图层、青海波背景、烟花、歌词动效、转场（纸门/扇形/竹帘）、结尾粒子都在这里。
- `assets/`：从 PSD 导出的红色 logo 图层（PNG + meta.json）。
- `data/`
  - `cues3.json`：最终逐字时间轴（已含人工修正）
  - `ana.json`：节拍
  - `onsets.json`：鼓点
  - 两个 srt
- `scripts/`：流程脚本
  - `export.py` / `crop.py`：导出 PSD
  - `analyze.py` / `onsets.py`：节拍和鼓点分析
  - `demo_voc2.py` / `align2.py`：对齐中文demo
  - `marks.py`：读 docx 里的颜色标注
  - `fixes.py`：人工修时
  - `build.py` / `build_render.py`：打包
  - `render.py`：逐帧渲染
- `fonts/`：演示佛系体（红字强调用），思源宋体 Heavy（歌词用）。

## 重新出片
```
python -I scripts/build.py assets src/template.html index.html
python -I scripts/build_render.py index.html data/恋花火_中文歌词.srt data/ana.json render.html
# 分三段并行渲染（30fps）
python -I scripts/render.py "file:///…/render.html?hud=0" 0 67 30 seg0.mp4 0
python -I scripts/render.py "file:///…/render.html?hud=0" 67 134 30 seg1.mp4 4
python -I scripts/render.py "file:///…/render.html?hud=0" 134 200.44 30 seg2.mp4 4
```
然后用 ffmpeg 把三段 concat 起来，2-pass 编码（3500k）并混入伴奏。

注意：`build_render.py` 和 `render.py` 里的字体、文件路径是本机路径，换机器时需要改。
