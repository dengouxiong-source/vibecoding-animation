# VibeCoding Animation

> 🌐 **在线导演选镜台（免下载直接看图选画风 + 看动态视频选镜头）**：https://dengouxiong-source.github.io/vibecoding-animation/

**在 AI 中只需一句话，从想法直达 1080P 代码电影成片。**

内置 **201 种全实景可视化画风（100% 附参考静帧，零空图占位）** 与 **124 张调校好的 Remotion 镜头配方卡（150 条内嵌 MP4 动态预览）**，支持 **人工选择** 与 **AI 自动选择（自动匹配全片统一画风与协调动画）** 双模式全流程，稳定交付 1080P 成片、多轨动效工作台、Freesound CC0 音效与剪映草稿。

![一句话调用与双模式全流程：一句话安装 → 一句话调用 → 人工选择 / AI 自动双模式 → 锁定统一画风与四段镜头 → Remotion 编码 → CC0 音效与抽帧终检 → 多端交付](assets/readme/workflow.gif)

---

## 🚀 在 AI 中使用，只需一句话

支持 **Antigravity / Claude Code / Codex** 等支持 Skill / 插件的 AI 编程助手。

### 1. 一句话安装技能
直接把下面这句话发给你的 AI 助手：
```text
帮我安装这个技能：https://github.com/dengouxiong-source/vibecoding-animation
```

### 2. 一句话调用制作（两种模式任选）

- **🤖 AI 自动选择模式（省心直出 · AI 自动统一画风与动画）**
  ```text
  用 vibecoding-animation 的 AI 自动模式，帮我制作一支 20 秒的「你的产品/主题」动画宣传片，自动选定一套统一画风和协调的运镜镜头直接出片。
  ```
- **🎛️ 人工选择模式（精细控盘 · 自己定画风与四段镜头）**
  ```text
  用 vibecoding-animation 帮我制作一支 20 秒的「你的产品/主题」动画宣传片，我想先自己选画风、开场、运镜、转场和收尾。
  ```
  > 💡 你也可以直接打开[在线导演选镜台](https://dengouxiong-source.github.io/vibecoding-animation/)（或本地 `director-picker.html`），看图选画风、悬停看 150 条动态样片选镜头，点「📋 导出导演指令给 AI」后粘贴发送即可。

> 若你只发了一句泛泛的制作需求（例如 `用 vibecoding-animation 帮我做一个 20 秒动画`），AI 会先弹出简洁的 **「人工选择 / AI 自动选择」二选一**，再进入完整制作流程。

---

## 核心特性

### 1. 完整双模式工作流（人工选择 × AI 自动选择）
- **🎛️ 人工选择模式**：通过可视化选镜台或对话内一步点选，亲手锁定 **1 套主画风 + 开场 + 中段运镜 + 转场 + 收尾**，写入 `DESIGN_SPEC.md` 严格执行，零擅自替换；交付后支持“只换开场 / 只换转场 / 只换画风”。
- **🤖 AI 自动选择模式**：AI 先理解任务主题、受众与情绪节奏，自动从 201 画风中锁定 **1 套全片统一的主画风**（严禁不同镜头画风打架），并从 124 张镜头配方卡中按能量曲线编排协调的开场、运镜、统一转场语法与收尾，读取真实 demo 源码一气呵成完成渲染、音效卡拍与独立逐帧质检。

### 2. 在线 / 离线可视化导演选镜台（`index.html` / `director-picker.html`）
访问在线选镜台，或仓库下载后直接双击根目录 **`director-picker.html`**（无需启动服务器）：
- **🎨 视觉画风库（201 种 · 100% 附实景参考静帧）**：按 9 大系列筛选、关键词搜索、点击看大图，选定主画风；
- **🎬 开场（11 张）/ 🎥 中段运镜与展示（92 张）/ ⚡ 转场（15 张）/ 🏁 收尾（6 张）**：全部 124 张卡片均内嵌 MP4 动态视频预览（150 个变体），支持悬停自动播放、多变体即时切换与全屏弹窗放大；
- **📋 一键导出导演指令**：填写主题、时长（15/20/30/45 秒）与画幅（16:9 / 9:16 / 1:1），一键复制结构化指令粘贴给 AI。

### 3. 双库统一按需检索脚本（`catalog_cli.py`）
零第三方依赖（Python 3.9+ 标准库），一条命令同时检索全部 325 条画风与镜头卡，避免撑爆上下文：
```bash
# 搜索画风或镜头卡
python skills/video-shotcraft/scripts/catalog_cli.py search 水墨
python skills/video-shotcraft/scripts/catalog_cli.py search card-stack

# 读取完整提示词或镜头配方卡
python skills/video-shotcraft/scripts/catalog_cli.py show B3
python skills/video-shotcraft/scripts/catalog_cli.py show orbit-ring-title-open

# 按系列/分类列出
python skills/video-shotcraft/scripts/catalog_cli.py list --type style --series X
python skills/video-shotcraft/scripts/catalog_cli.py list --type shot --category transition
```

---

## 手动命令行安装（可选）

### Antigravity 插件安装
```bash
git clone https://github.com/dengouxiong-source/vibecoding-animation.git ~/.gemini/config/plugins/video-shotcraft
```

### Claude Code / Codex Skill 安装
```bash
git clone https://github.com/dengouxiong-source/vibecoding-animation.git vibecoding-animation
ln -s "$(pwd)/vibecoding-animation/skills/video-shotcraft" ~/.claude/skills/video-shotcraft
```

### 重新生成可视化挑选器（新增自定义画风或镜头卡后运行）
```bash
python scripts/build_director_picker.py
```

---

## 目录结构

```text
vibecoding-animation/
├── index.html                             # GitHub Pages 在线导演选镜台入口
├── director-picker.html                   # 离线可视化导演选镜台（双击直接打开）
├── plugin.json                            # Antigravity 插件清单
├── LICENSE                                # Apache-2.0（video-shotcraft 及本仓库新增脚本）
├── NOTICE                                 # 完整上游来源、修改记录与双协议说明
├── assets/
│   ├── logo.svg                           # 插件图标
│   └── readme/workflow.gif                # GitHub 调用与双模式流程小动画
├── scripts/
│   └── build_director_picker.py           # 选镜台自动生成脚本
└── skills/video-shotcraft/
    ├── SKILL.md                           # 技能总入口（人工选择 / AI 自动选择双模式）
    ├── director-picker.html               # 技能内嵌版离线选镜台
    ├── scripts/
    │   └── catalog_cli.py                 # 201 实景画风 + 124 镜头卡统一检索 CLI
    ├── references/
    │   ├── shot-selector.md               # 双模式选型规范（人工选镜 & AI 自动统一定调）
    │   └── shots/                         # 124 张 Remotion 镜头配方卡（10 类）
    ├── demos/                             # 150 个镜头 Remotion 参考源码
    ├── workbench/                         # 多轨可视化动效工作台
    └── assets/
        ├── lib/                           # 可复用 Remotion 组件
        ├── scripts/sfx-source.py          # Freesound CC0 音效按需检索下载工具
        └── style-library/                 # 精选 201 种全实景画风提示词 + 201 张静帧 + 原许可
            ├── CODE-ANIMATION-PROMPTS-LICENSE.md
            ├── attribution.md
            ├── style-catalog.json
            └── library/
```

---

## 开源协议与致谢

本项目坚持**完全免费开源共享**，清晰保留全部上游署名与原始许可（详见 [LICENSE](LICENSE) 与 [NOTICE](NOTICE)）：
- **`video-shotcraft` 镜头库、工作台与本仓库新增工具**：遵循 **Apache-2.0 协议**（Copyright 2026 Wei Yihao）。原仓库的个人二维码、赞助商图片与非 Apache-2.0 音频已清理。
- **`assets/style-library/`（201 种实景风格提示词与参考静帧）**：源自 [XiaoyeCodes/code-animation-prompts](https://github.com/XiaoyeCodes/code-animation-prompts)（原整理者：B站 **俯仰观照**；封装维护：**XiaoyeCodes**；社区静帧：**Strange Leo**；第三方 MIT 库：**LemoLab**、**Bae-ChangHyun**），已精简清理全部无图纯文字条目及多余卡通风（卡通保留 `K1 扁平矢量`），并为 7 个精确规格 `X` 界面风代码补绘了参考静帧。保留原始 `CODE-ANIMATION-PROMPTS-LICENSE.md` 与 `第三方许可/`，**免费使用、免费分享，禁止包装成付费课程或付费 Skill 出售**。
