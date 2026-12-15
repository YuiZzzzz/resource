---
name: lyric-vj-video
description: 为 最终手段ParalleL 的偶像歌曲制作歌词 VJ / PV 视频：从有唱词版、伴奏、歌词和风格说明出发，经过对时、结构分析、按段落设计、Canvas 实现，渲染出伴奏版和导唱核对版。素材和成果按歌存放在 YuiZzzzz/resource 仓库。
---

# 歌词 VJ 视频工作流

这是这个 skill 的完整版本，所在仓库是 `YuiZzzzz/resource`。Claude 那边装的 lyric-vj-video 只是启动器，负责把仓库拉下来，然后让你读这份文件。

- 用户：yui。用中文回复。
- 下面的路径都相对于仓库根目录。`$SKILL` 指 `skills/lyric-vj-video`。

## 仓库里有什么

```
skills/lyric-vj-video/      ← 本 skill（方法，比较稳定）
  SKILL.md                    总流程（本文件）
  references/                 各步骤的详细做法，做到哪一步再读哪一份
  scripts/                    结构分析、对时、检查页、渲染、抽帧脚本（用法见 scripts/README.md）
  assets/                     检查页模板、新歌 README 模板、renderAt 页面骨架
知识库/                      ← 品味（不断增长）：参考资料和 笔记.md
歌曲/<歌名>/                 ← 每首歌的素材、时间轴、工程和成片
```

方法写在 skill 里，审美偏好写在 `知识库/笔记.md` 里。从修改意见中提炼出的通用规律，写进笔记，不写进本 skill。只有流程或工具本身变了，才改本 skill。

## 流程总览

| 步骤 | 做什么 | 细节 |
|---|---|---|
| 0 | 读 `知识库/笔记.md` 和与本歌风格相关的参考；归档用户新发来的参考 | `references/01_仓库与提交.md` |
| 1 | 建 `歌曲/<歌名>/` 全套文件夹（README 用 `assets/歌曲README模板.md`）；收集输入，缺什么一次问完 | `references/02_收集输入.md` |
| 2 | 对时：人声分离 → ASR → 逐字对齐 → 检查页 → 用户校对 → 写入 `01_对时/lines.json` | `references/03_对时.md` |
| 3 | 结构：allin1 + `structure.py` 出草稿，用户确认后写入 `02_结构/structure.md` | `references/04_结构.md` |
| 4 | 按段落设计背景、排版、logo 状态 | `references/05_设计.md` |
| 5 | 用单文件 Canvas 实现 `renderAt(t)`（从 `assets/renderAt骨架.html` 起步） | `references/06_实现.md` |
| 6 | 审阅片段 → 逐条改 | `references/07_渲染与交付.md` |
| 7 | 并行渲染、编码、检查、交付；用户说「定稿」时标记定稿 | `references/07_渲染与交付.md` |

依赖安装和网络放行见 `references/环境.md`。

## 每一轮都要做
- 更新 `歌曲/<歌名>/README.md`：当前版本、定稿、待改意见、特殊规则。
- 修改意见中能长期通用的部分，提炼进 `知识库/笔记.md`。
- 按 `references/01_仓库与提交.md` 提交并推送；大文件要分批。
- 成片同时复制到 `/mnt/project-files/design/vj/<歌名>/`（目录存在时）。
