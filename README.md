# 最终手段ParalleL · 歌词 VJ 仓库

这个仓库就是 **lyric-vj-video** skill 的完整本体：方法在 `skills/lyric-vj-video/`，审美积累在 `知识库/`，每首歌的东西在 `歌曲/`。
Claude 里装的 lyric-vj-video 只是启动器：拉取本仓库，然后按 `skills/lyric-vj-video/SKILL.md` 执行。改流程只改这里。

```
歌曲/<歌名>/
  README.md     这首歌的状态：当前版本、定稿、待改意见
  00_素材/      有唱词版、伴奏、原曲、歌词（含重点标注）、风格说明和参考图
  01_对时/      lines.json（逐字时间轴，最终以这个为准）、srt
  02_结构/      structure.md（段落结构：人工确认版 + 自动结果）
  03_工程/      vN/ 每一版的完整工程（src、scripts、data、README），定稿版标「_定稿」
  04_审阅/      审阅片段
  05_成片/      完整版vN/（伴奏版 + 导唱核对版）
skills/lyric-vj-video/
  SKILL.md      总流程
  references/   每一步的详细做法、环境安装
  scripts/      结构分析、对时、检查页、渲染、抽帧、打包
  assets/       检查页模板、歌曲 README 模板、renderAt 骨架
知识库/         背景制作、文字排版、转场、配色字体的知识和参考，见 知识库/README.md
```
