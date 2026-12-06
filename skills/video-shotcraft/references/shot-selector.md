<!--
  Modified / Added as part of video-shotcraft-custom (open-source integration of Vincentwei1021/video-shotcraft & XiaoyeCodes/code-animation-prompts).
  Change summary: Upgraded Director Shot Selector to dual-axis "341 Visual Styles × 124 Remotion Shot Cards" with offline visual picker (director-picker.html) and unified CLI (scripts/catalog_cli.py).
-->

# shot-selector — 导演前置选镜与画风规范（341 画风 × 124 镜头卡 · 零随机）

本规范彻底消除“Agent 黑盒随机选镜/选画风”的问题：编写任何 Remotion 代码前，必须由用户亲自锁定
**视觉画风（Style）+ 开场（Opening）+ 中段运镜/展示（Mid-Section）+ 转场（Transitions）+ 收尾（Outro）**，
并写入工程 `DESIGN_SPEC.md` 严格执行。

---

## 1. 两种选镜入口（用户任选其一）

1. **离线可视化挑选器（推荐看图选）**：
   双击打开技能目录或仓库根目录下的 **`director-picker.html`**（纯离线，Chrome/Edge 直接打开，无需服务器）：
   - 浏览 **341 种视觉画风（196 张真实参考静帧可点击放大）** + **124 张 Remotion 镜头配方卡**；
   - 按 5 个标签页（画风 / 开场 / 中段 / 转场 / 收尾）勾选后，点「📋 导出导演指令给 AI」粘贴发给 Agent，即刻锁定执行。
2. **对话内交互多选题（默认自动触发）**：
   当用户直接发来新片需求且未贴出锁定配方、也未明确要求“全权随机决定 / 直接用 Ink Press 模板”时，
   Agent **必须先调用交互多选题工具（如 Antigravity 的 `ask_question`）** 一次性发起选镜提问（4–5 题）：
   - **Q1 视觉画风与皮肤（Style）**：产品原生品牌色板，或从 341 种风格库精选 3–5 个编号（如 `B3 粒子聚形`、`Z1 水墨`、`Z5 剪纸`、`R1 霓虹雨夜`、`H1 Biennale Yellow`、`X7 英雄漫画`、`M6 苹果发布会风`）
   - **Q2 开场镜头（Opening，单选）**
   - **Q3 中段运镜与核心展示（Mid-Section & Camera，多选 2–4 个）**
   - **Q4 转场风格（Transitions，单选锁死）**
   - **Q5 收尾定版（Outro，单选）**

---

## 2. 统一按需检索命令（严禁把 465 份文件全塞进上下文）

制作与选型时，使用标准库 Python 脚本 `scripts/catalog_cli.py` 按需检索：

```bash
# 同时检索 341 画风 + 124 镜头卡
python "<技能目录>/scripts/catalog_cli.py" search 水墨
python "<技能目录>/scripts/catalog_cli.py" search 粒子 --type style --series AG
python "<技能目录>/scripts/catalog_cli.py" search 扇形 --type shot --category ui-entrance

# 列出某一系列画风或某一分类镜头
python "<技能目录>/scripts/catalog_cli.py" list --type style --series Z
python "<技能目录>/scripts/catalog_cli.py" list --type shot --category opening

# 读取单个画风提示词或镜头配方卡全文
python "<技能目录>/scripts/catalog_cli.py" show B3
python "<技能目录>/scripts/catalog_cli.py" show card-stack
```

### 341 种画风库 10 大系列速查（来自 `code-animation-prompts`）
| 系列代号 | 名称 | 数量 | 定位与职责 |
|---|---|---:|---|
| `AG` | A–G 代码样片 | 26 | 粒子、字雨、丝线、水墨晕开、雨窗、光影等确定性 Canvas/SVG 视觉样片（全部有静帧） |
| `M` | 动态叙事风格 | 40 | 全片叙事结构与节奏模板（如 `M5 一镜到底`、`M6 苹果发布会风`、`M18 3Blue1Brown`、`M23 五幕讲解`） |
| `K` | 卡通画风 | 38 | 扁平矢量、Q 版、清线漫画、水彩、粘土、折纸、像素、蓝图等角色与画面画风 |
| `Z` | 中国风 | 15 | 水墨、工笔、写意、山水、剪纸、皮影、敦煌、青花、木版画、书法等国风美学 |
| `H` | 现成版式 | 12 | 成套配色与杂志/海报级字体排版系统（如 `H1 Biennale Yellow`、`H8 Cobalt Grid`） |
| `L` | Lemo-Opuscar | 59 | 含完整视觉做法的多题材风格（新闻、地图简报、点云扫描、爆炸图、灯箱等，全部有静帧） |
| `V` | mg-styles-15 | 15 | 现代动态图形（Motion Graphics）视觉语言 |
| `X` | code-video | 31 | 终端、热敏小票、地铁图、蓝图、白板、新闻、侦探板等主题化代码视频风格 |
| `R` | 视觉参考 | 7 | 霓虹雨夜、像素赛博、东方赛博、美漫等强风格视觉参考（全部有静帧） |
| `O` | 奥斯卡电影画风 | 98 | 98 部经典电影的色彩、布光与构图视觉参考 |

### 124 张 Remotion 镜头配方卡 4 大导演环节速查（来自 `video-shotcraft`）
- **开场（Opening · 11 张）**：`orbit-ring-title-open`（环形卡阵公转）、`text-as-mask`（巨字镂空穿越）、`spotlight-hero-card`（暗场聚光灯单卡）、`magician-card-flourish`（星芒弹射自旋）、`crane-rise-reveal`（升降臂拉升）、`brand-ink-open`（墨线压印）、`fracture`（5×5 碎片聚合）、`icon-field-colorize`（图标点阵翻色）、`letterspace-materialize`、`stroke-segment-build`、`dataviz-landscape-open`
- **中段运镜与核心展示（92 张，涵盖 Camera / UI / Interaction / Data / Typography / Effects / Rhythm）**：`card-stack`（九卡加速发牌展扇）、`glass-pill-dictation-typing`（磨砂玻璃打字光退）、`space-camera-moves · exploded-view`（3D 爆炸拆解）、`graze-face-tour`（贴面游走）、`cursor-flyover`（光标飞越点击）、`chart-live-moves · axis-rescale-shock`（轴爆表重标）、`chart-live-moves · oscilloscope-stream`（实时示波）、`terminal-3d`（3D 多终端）、`steep-tilt-glide`（60° 侧立滑移）、`crash-zoom-punch`（急推冲击）等
- **转场（Transitions · 15 张）**：`shot-transitions · flash-cut`（干净光闪切）、`shot-transitions · whip-pan`（高速甩镜）、`shot-transitions · mask-wipe`（穿窗遮罩擦除）、`circle-match-iris`（圆心光圈）、`card-flock-tumble`（三卡翻飞烟雾环）、`bottom-push-stack-wipe`（底边上推换章）、`transition-hidden-cut`（隐形无痕切）、`wipe-transitions · blinds-slice`（百叶窗切条）、`tear-streak-transitions · glitch-displace`（故障撕裂）
- **收尾（Outro · 6 张）**：`outro-group-photo-launch`（四方飞入发布会合影）、`ui-to-brand-morph · input-morph-assemble`（输入框变形拼标）、`ui-to-brand-morph · icon-flip-bloom`（图标翻转变身）、`logo-shrink-wordmark-lockup`（光环收束字标）、`ui-strip-away-outro`（减法蒸发收尾）、`grain-dissolve`（颗粒噪点凝聚）

---

## 3. 画风 × 运镜融合与配方锁定规则

1. **职责解耦（严禁画风打架）**：
   - 最多选 **1 个主视觉画风（如 `Z5` / `B3` / `R1`）** 决定色彩、材质、字体氛围与背景特效；
   - 可选叠加 **1 个 M 系列叙事结构** 指导全片段落节奏；
   - 用 **video-shotcraft 镜头卡** 决定每一镜的物理运动曲线、缓动、时值、3D 机位与转场，按主画风重新蒙皮（替换色板、字体、表面质感与粒子/背景层，保留 demo 源码中已调校的缓动与“已知坑”参数）。
2. **纯 Canvas 风格无缝嵌入 Remotion**：
   遇到 A–G 等 Canvas 视觉样片（如粒子聚形、水墨晕开、光速穿梭），在 Remotion 场景组件中用 `<canvas>` 按 `t = useCurrentFrame() / fps` 驱动确定性绘制，确保与其余 DOM/SVG 镜头共享同一时间轴与音效轨。
3. **强制锁定与局部单换**：
   - 用户确认后立即把 `画风编号 + 四段镜头卡` 写入工程 `DESIGN_SPEC.md` 的 `Locked Shot Plan`，禁止擅自替选；
   - 交付后支持“只换画风”或“只换开场/转场”，其余已锁定模块保持不动；
   - 阶段 7 独立终检必须核验成片是否 100% 匹配 `Locked Shot Plan`。
