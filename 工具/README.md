# 歌词 VJ 工具箱

| 文件 | 用途 |
|---|---|
| `structure.py` | 自动列歌曲结构（Intro/A/B/副歌/post-chorus/间奏/dancebreak/bridge/Outro）。先跑 allin1 + demucs 人声分离，再按人声有无和 allin1 分段切分。恋花火实测 16 段里 14 段边界和人工标注误差 ≤2s。 |
| `asr.py` | sherpa-onnx SenseVoice（中/日/英/韩/粤）逐 token 识别，12s 窗 10s 步。 |
| `align_asr.py` + `fill.py` | 拼音相似度 DP 把歌词逐字对到识别结果上，空缺用人声峰值补。 |
| `srt_check.py` + `srt_check.html` | 生成对时检查页：黑屏、音乐、逐字亮起、重点字标色，可整体偏移、Enter 卡下一句、导出 SRT/JSON。 |
| `render.py` | Playwright 逐帧渲染 `renderAt(t)` 页面，4 段并行。 |
| `sheet.py` | 抽帧拼图检查。 |

## 环境
```
uv venv -p 3.11 al11 && . al11/bin/activate
uv pip install all-in-one-mps "madmom @ git+https://github.com/CPJKU/madmom"   # allin1（纯 PyTorch 版，CPU 可跑）
HF_HUB_DISABLE_XET=1 python -c "import allin1; allin1.analyze('song.wav', out_dir='out', device='cpu')"
python -m demucs --two-stems vocals -o sep song.wav
python structure.py song.wav out/song.json sep/htdemucs/song/vocals.wav
pip install sherpa-onnx pypinyin librosa     # 对时；SenseVoice 模型从 k2-fsa/sherpa-onnx GitHub releases 下载
```
需要放行的网络：huggingface.co、us.aws.cdn.hf.co、cas-server.xethub.hf.co（allin1 模型），dl.fbaipublicfiles.com（demucs 模型）。
