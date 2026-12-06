# VibeCoding Animation（341 画风 × 124 镜头卡 · 全开源可视化动画工作流）

> 🌐 **在线导演选镜台（免下载直接看图选画风与镜头）**：https://dengouxiong-source.github.io/vibecoding-animation/

一个**完全免费开源**的 Remotion 代码视频创作插件 / Agent Skill，深度融合了两大开源生态：

1. **[video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft)**（Apache-2.0）：提供 **124 张调校好的 Remotion 镜头配方卡（150 个镜头）**、物理缓动/运镜源码、Freesound CC0 音效选材与对齐、动效工作台及独立终检流水线；
2. **[code-animation-prompts](https://github.com/XiaoyeCodes/code-animation-prompts)**（免费开源分享 + 原第三方许可）：全量整合 **341 种视觉画风与叙事提示词（10 大系列 + 196 张真实参考静帧）**，涵盖国风水墨/剪纸/敦煌、粒子/丝线/雨窗、赛博/美漫/蓝图、杂志版式与 40 种全片叙事模板。

> **为什么做这个融合版？**
> 解决做 AI 代码动画时的核心痛点——**开场、中段运镜、转场、收尾和画风不再由 AI 黑盒随机决定**，而是由你像导演一样先可视化挑好整套配方，再让 AI 零随机落地成 1080P Remotion 成片。

---

## 核心特性

### 1. 离线可视化导演选镜台（`director-picker.html`）
仓库下载后，直接双击打开根目录的 **`director-picker.html`**（纯离线 HTML，无需启动服务器）：
- **🎨 视觉画风库（341 种 · 196 张静帧）**：按 10 大系列筛选、关键词搜索、点击看大图，选定主画风与可选 M 系列叙事结构；
- **🎬 开场（11 张）/ 🎥 中段运镜与展示（92 张）/ ⚡ 转场（15 张）/ 🏁 收尾（6 张）**：按导演四大环节直接勾选锁定，并可一键跳转到在线样片画廊预览动效；
- **📋 一键导出导演指令**：填写主题、时长（15/20/30/45 秒）与画幅（16:9 / 9:16 / 1:1），一键复制结构化指令粘贴给 AI，严格按所选配方出片。

### 2. 对话内默认强制前置选镜（零随机）
即使没有提前打开网页挑选器，只要在对话中调用本插件制作新视频，Agent 也会默认先通过交互多选题让你亲手选定**画风 + 开场 + 中段运镜 + 转场 + 收尾**，写入 `DESIGN_SPEC.md` 锁定后再写代码。交付后支持“只替换开场或转场”，其他镜头不动。

### 3. 双库统一按需检索脚本（`catalog_cli.py`）
零第三方依赖（Python 3.9+ 标准库），一条命令同时检索全部 465 条画风与镜头卡，避免撑爆上下文：
```bash
# 搜索画风或镜头卡
python skills/video-shotcraft/scripts/catalog_cli.py search 水墨
python skills/video-shotcraft/scripts/catalog_cli.py search card-stack

# 读取完整提示词或镜头配方卡
python skills/video-shotcraft/scripts/catalog_cli.py show B3
python skills/video-shotcraft/scripts/catalog_cli.py show orbit-ring-title-open

# 按系列/分类列出
python skills/video-shotcraft/scripts/catalog_cli.py list --type style --series Z
python skills/video-shotcraft/scripts/catalog_cli.py list --type shot --category transition
```

---

## 安装方式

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
├── director-picker.html                   # 离线可视化导演选镜台（双击直接打开）
├── plugin.json                            # Antigravity 插件清单
├── LICENSE                                # Apache-2.0（video-shotcraft 及本仓库新增脚本）
├── NOTICE                                 # 完整上游来源、修改记录与双协议说明
├── scripts/
│   └── build_director_picker.py           # 挑选器自动生成脚本
└── skills/video-shotcraft/
    ├── SKILL.md                           # 技能总入口（默认导演选镜模式）
    ├── director-picker.html               # 技能内嵌版离线挑选器
    ├── scripts/
    │   └── catalog_cli.py                 # 341 画风 + 124 镜头卡统一检索 CLI
    ├── references/
    │   ├── shot-selector.md               # 导演前置选镜与画风×运镜融合规范
    │   └── shots/                         # 124 张 Remotion 镜头配方卡（10 类）
    ├── demos/                             # 150 个镜头 Remotion 参考源码
    ├── workbench/                         # 多轨可视化动效工作台
    └── assets/
        ├── lib/                           # 可复用 Remotion 组件
        ├── scripts/sfx-source.py          # Freesound CC0 音效按需检索下载工具
        └── style-library/                 # 全量 341 种画风提示词 + 196 张静帧 + 原许可
            ├── CODE-ANIMATION-PROMPTS-LICENSE.md
            ├── attribution.md
            ├── style-catalog.json
            └── library/
```

---

## 开源协议与致谢

本项目坚持**完全免费开源共享**，清晰保留全部上游署名与原始许可（详见 [LICENSE](LICENSE) 与 [NOTICE](NOTICE)）：
- **`video-shotcraft` 镜头库、工作台与本仓库新增工具**：遵循 **Apache-2.0 协议**（Copyright 2026 Wei Yihao）。原仓库的个人二维码、赞助商图片与非 Apache-2.0 音频已清理。
- **`assets/style-library/`（341 种风格提示词与 196 张静帧）**：来自 [XiaoyeCodes/code-animation-prompts](https://github.com/XiaoyeCodes/code-animation-prompts)（原整理者：B站 **俯仰观照**；封装维护：**XiaoyeCodes**；社区静帧：**Strange Leo**；第三方 MIT 库：**LemoLab**、**Vincentwei1021**、**Bae-ChangHyun**）。保留原始 `CODE-ANIMATION-PROMPTS-LICENSE.md` 与 `第三方许可/`，**免费使用、免费分享，禁止包装成付费课程或付费 Skill 出售**。
