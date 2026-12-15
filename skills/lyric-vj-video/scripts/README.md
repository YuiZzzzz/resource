# scripts

在仓库根目录运行时，路径写 `skills/lyric-vj-video/scripts/<脚本>`。环境安装见 `../references/环境.md`。

| 文件 | 用途 |
|---|---|
| `structure.py` | 自动列歌曲结构（Intro/A/B/副歌/post-chorus/间奏/dancebreak/bridge/Outro）。先跑 allin1 + demucs 人声分离，再按人声有无和 allin1 分段切分。恋花火实测 16 段里 14 段边界和人工标注误差 ≤2s。 |
| `asr.py` | sherpa-onnx SenseVoice（中/日/英/韩/粤）逐 token 识别，12s 窗 10s 步。 |
| `align_asr.py` + `fill.py` | 拼音相似度 DP 把歌词逐字对到识别结果上，空缺用人声峰值补。 |
| `srt_check.py`（模板在 `../assets/srt_check.html`） | 生成对时检查页：黑屏、音乐、逐字亮起、重点字标色，可整体偏移、Enter 卡下一句、导出 SRT/JSON。 |
| `render.py` | Playwright 逐帧渲染 `renderAt(t)` 页面，4 段并行。 |
| `sheet.py` | 抽帧拼图检查。 |
