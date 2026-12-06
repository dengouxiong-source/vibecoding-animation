<!--
  Modified / Added as part of vibecoding-animation (open-source integration of Vincentwei1021/video-shotcraft & XiaoyeCodes/code-animation-prompts).
  Change summary: Dual-Mode Director Shot Selector (Manual Selection + AI Auto-Curate Unified Style & Motion) over 201 verified visual styles × 124 Remotion shot cards (150 video previews).
-->

# shot-selector — 双模式画风与镜头选型规范（201 实景画风 × 124 镜头卡）

本规范定义完整视频制作的 **双模式选型体系**——无论走 **人工选择** 还是 **AI 自动选择**，写任何 Remotion 代码前都必须先锁定 **1 套全片统一主画风 + 四段协调镜头（开场 / 中段运镜 / 转场 / 收尾）**，并写入工程 `DESIGN_SPEC.md` 的 `Locked Shot Plan` 严格执行。

---

## 0. 开工分流：人工选择 vs AI 自动选择

- **直接判定**：
  - 用户已贴出选镜台导出的锁定配方，或已点名具体画风/镜头卡 → 直接走 **模式 A（人工选择·已锁定）**；
  - 用户明确说“AI 自动选 / 全自动 / 你帮我自动配统一画风和动画 / 直接出片” → 直接走 **模式 B（AI 自动选择）**。
- **未指明模式（仅发来一句话需求）**：
  先用交互单选工具（如 `ask_question`）问 1 题二选一：
  - **人工选择（推荐精细控盘）**：自己挑选主画风与四段镜头（可跳转选镜台看图/看视频选，或在对话中一步点选）；
  - **AI 自动选择（一句话省心直出）**：AI 根据任务自动选定 **1 套全片统一主画风 + 风格协调的开场/运镜/转场/收尾**，一气呵成渲染交付。

---

## 1. 模式 A：人工选择入口（两种任选其一）

1. **可视化导演选镜台（推荐看图+看视频预览）**：
   - 在线直达：https://dengouxiong-source.github.io/vibecoding-animation/
   - 本地离线：双击仓库或技能目录下的 **`director-picker.html`**（纯离线 HTML，无需启动服务器）；
   - 浏览 **201 种 100% 带实景参考静帧的画风（点击放大）** + **124 张 Remotion 镜头卡（150 条内嵌 MP4 动态预览，悬停播放、多变体切换、点击放大）**；
   - 按 5 个标签页（画风 / 开场 / 中段 / 转场 / 收尾）勾选后，点「📋 导出导演指令给 AI」粘贴发给 Agent，即刻锁定执行。
2. **对话内一步点选（无需打开网页）**：
   Agent 调用交互多选题工具（如 Antigravity 的 `ask_question`）一次性发起选镜提问（4–5 题）：
   - **Q1 视觉画风与皮肤（Style）**：产品原生品牌色板，或从 201 种实景画风库精选 3–5 个编号（如 `B3 粒子聚形`、`C1 水墨晕开`、`L19 中国水墨`、`Z5 剪纸`、`R1 霓虹雨夜`、`H1 Biennale Yellow`、`X14 CRT 终端`、`X17 蓝图`、`K1 扁平矢量`）
   - **Q2 开场镜头（Opening，单选）**
   - **Q3 中段运镜与核心展示（Mid-Section & Camera，多选 2–4 个）**
   - **Q4 转场风格（Transitions，单选锁死全片统一转场语法）**
   - **Q5 收尾定版（Outro，单选）**

---

## 2. 统一按需检索命令（严禁把 325 份文件全塞进上下文）

人工确认后、或 AI 自动选型时，统一使用标准库 Python 脚本 `scripts/catalog_cli.py` 按需检索：

```bash
# 同时检索 201 实景画风 + 124 镜头卡（共 325 条）
python "<技能目录>/scripts/catalog_cli.py" search 水墨
python "<技能目录>/scripts/catalog_cli.py" search 粒子 --type style --series AG
python "<技能目录>/scripts/catalog_cli.py" search 扇形 --type shot --category ui-entrance

# 列出某一系列画风或某一分类镜头
python "<技能目录>/scripts/catalog_cli.py" list --type style --series X
python "<技能目录>/scripts/catalog_cli.py" list --type shot --category opening

# 读取单个画风完整提示词或镜头配方卡全文
python "<技能目录>/scripts/catalog_cli.py" show B3
python "<技能目录>/scripts/catalog_cli.py" show card-stack
```

### 201 种实景画风库 9 大系列速查（100% 附参考静帧）
| 系列代号 | 名称 | 数量 | 定位与职责 |
|---|---|---:|---|
| `AG` | A–G 代码样片 | 26 | 粒子、字雨、丝线、水墨晕开、雨窗、光影等确定性 Canvas/SVG 视觉样片 |
| `L` | Lemo-Opuscar | 59 | 新闻、地图简报、点云扫描、爆炸图、中国水墨、皮影、丝网印刷等多题材视觉风格 |
| `O` | 奥斯卡电影画风 | 98 | 98 部经典电影的色彩、布光与构图视觉参考 |
| `R` | 视觉参考 | 7 | 霓虹雨夜、像素赛博、东方赛博、美漫等强风格视觉参考 |
| `X` | code-video 精选界面风 | 7 | `X11 翻牌显示板`、`X12 霓虹灯牌`、`X14 CRT 终端`、`X15 热敏小票`、`X16 地铁线路图`、`X17 蓝图`、`X31 数学证明讲课` |
| `K` | 卡通画风（精选） | 1 | `K1 扁平矢量` |
| `Z` | 中国风（精选） | 1 | `Z5 剪纸`（另有 `C1 水墨晕开`、`L19 中国水墨`、`L24 皮影戏`、`L26 窗花剪纸` 等） |
| `H` | 现成版式（精选） | 1 | `H1 Biennale Yellow` 艺术双年展杂志封面 |
| `M` | 动态叙事（精选） | 1 | `M1 白板手绘讲解` |

### 124 张 Remotion 镜头配方卡 4 大导演环节速查（来自 `video-shotcraft`）
- **开场（Opening · 11 张）**：`orbit-ring-title-open`（环形卡阵公转）、`text-as-mask`（巨字镂空穿越）、`spotlight-hero-card`（暗场聚光灯单卡）、`magician-card-flourish`（星芒弹射自旋）、`crane-rise-reveal`（升降臂拉升）、`brand-ink-open`（墨线压印）、`fracture`（5×5 碎片聚合）、`icon-field-colorize`（图标点阵翻色）、`letterspace-materialize`、`stroke-segment-build`、`dataviz-landscape-open`
- **中段运镜与核心展示（92 张，涵盖 Camera / UI / Interaction / Data / Typography / Effects / Rhythm）**：`card-stack`（九卡加速发牌展扇）、`glass-pill-dictation-typing`（磨砂玻璃打字光退）、`space-camera-moves · exploded-view`（3D 爆炸拆解）、`graze-face-tour`（贴面游走）、`cursor-flyover`（光标飞越点击）、`chart-live-moves · axis-rescale-shock`（轴爆表重标）、`chart-live-moves · oscilloscope-stream`（实时示波）、`terminal-3d`（3D 多终端）、`steep-tilt-glide`（60° 侧立滑移）、`crash-zoom-punch`（急推冲击）等
- **转场（Transitions · 15 张）**：`shot-transitions · flash-cut`（干净光闪切）、`shot-transitions · whip-pan`（高速甩镜）、`shot-transitions · mask-wipe`（穿窗遮罩擦除）、`circle-match-iris`（圆心光圈）、`card-flock-tumble`（三卡翻飞烟雾环）、`bottom-push-stack-wipe`（底边上推换章）、`transition-hidden-cut`（隐形无痕切）、`wipe-transitions · blinds-slice`（百叶窗切条）、`tear-streak-transitions · glitch-displace`（故障撕裂）
- **收尾（Outro · 6 张）**：`outro-group-photo-launch`（四方飞入发布会合影）、`ui-to-brand-morph · input-morph-assemble`（输入框变形拼标）、`ui-to-brand-morph · icon-flip-bloom`（图标翻转变身）、`logo-shrink-wordmark-lockup`（光环收束字标）、`ui-strip-away-outro`（减法蒸发收尾）、`grain-dissolve`（颗粒噪点凝聚）

---

## 3. 画风 × 运镜融合与配方锁定规则（双模式共用）

1. **职责解耦（严禁画风打架）**：
   - 全片**只允许锁定 1 套主视觉画风**（如产品原生色板，或 201 实景画风库中的 1 个编号如 `B3` / `C1` / `Z5` / `R1` / `X17`），统一决定背景、色板、材质、字体氛围与光效；
   - 用 **video-shotcraft 镜头卡** 决定每一镜的物理运动曲线、缓动、时值、3D 机位与转场，按主画风重新蒙皮（替换色板、字体、表面质感与粒子/背景层，**保留 demo 源码中已调校的缓动与“已知坑”参数**）。
2. **纯 Canvas 风格无缝嵌入 Remotion**：
   遇到 A–G 等 Canvas 视觉样片（如粒子聚形、水墨晕开、光速穿梭），在 Remotion 场景组件中用 `<canvas>` 按 `t = useCurrentFrame() / fps` 驱动确定性绘制，确保与其余 DOM/SVG 镜头共享同一时间轴与音效轨。
3. **配方锁定与局部单换**：
   - 无论人工选定还是 AI 自动选定，开工前必须把 `画风编号 + 四段镜头卡` 写入工程 `DESIGN_SPEC.md` 的 `Locked Shot Plan`；
   - 交付后支持用户说“只换画风”或“只换开场/转场”，其余已锁定模块保持不动；
   - 阶段 7 独立终检必须核验成片是否 100% 匹配 `Locked Shot Plan` 且全片视觉统一。

---

## 4. 模式 B：AI 自动选择模式（AI Auto-Curate · 统一画风与动画协议）

当用户选择或触发 **AI 自动选择模式** 时，Agent 不向用户抛出一堆专业编号，而是严格按以下 4 步自动完成高质量统一选型并一气呵成制作：

1. **任务解构（Task Brief）**：提炼主题类型、目标受众、核心卖点（3–4 点）、时长与情绪曲线（低→高→落定呼吸）。若用户给了真实产品网址/本地工程，先做最小只读检查提取真实品牌视觉与截图素材。
2. **单一主画风自动匹配（201 选 1，严禁混搭）**：
   参考以下映射并用 `catalog_cli.py search/show` 确认完整规格，**只锁 1 套主画风**：
   - **AI / SaaS / 科技产品发布**：优先「产品原生设计系统」或暗场精密风（如 `B3 粒子聚形`、`L04 点云扫描`、`L05 爆炸拆解`、`X17 蓝图`）；
   - **开发者工具 / CLI / 代码演示**：终端/工程美学（如 `X14 CRT 终端`、`X17 蓝图`、`X11 翻牌显示板`、`L01 代码高亮`）；
   - **数据洞察 / 知识科普 / 教学讲解**：清晰信息层级（如 `X31 数学证明讲课`、`M1 白板手绘讲解`、`X16 地铁线路图`、`L07 地图简报`）；
   - **东方国风 / 文化 / 非遗叙事**：中式材质统一（如 `C1 水墨晕开`、`L19 中国水墨`、`Z5 剪纸`、`L24 皮影戏`）；
   - **电影感品牌故事 / 情绪大片**：从 `O` 奥斯卡 98 部经典电影画风或 `R` 视觉参考中精选 1 部契合色温与布光的画风（如 `R1 霓虹雨夜`）；
   - **轻松趣味 / 扁平潮酷 / 海报视觉**：`K1 扁平矢量`、`H1 Biennale Yellow`、`X12 霓虹灯牌`、`X15 热敏小票`。
3. **协调镜头编排（124 卡按能量曲线编排，零重复手法）**：
   - **开场（1 张）**：与主画风气质对齐（精密科技用 `orbit-ring-title-open` / `spotlight-hero-card`；强叙事/海报用 `text-as-mask` / `brand-ink-open`；结构拆解用 `stroke-segment-build` / `fracture`）；
   - **中段（2–4 张）**：每个镜头只讲 1 个核心信息、只用 1 种动效手法（不重复），优先从真实 demo TSX 源码继承物理缓动；
   - **转场（1 套统一语法）**：全片只锁定 **1 种主转场风格**（例如全片统一 `flash-cut` 或 `whip-pan` 或 `mask-wipe`），避免一镜一种转场导致割裂；
   - **收尾（1 张）**：品牌落定并预留 ≥1.0s 呼吸定格（如 `logo-shrink-wordmark-lockup` / `outro-group-photo-launch` / `ui-to-brand-morph`）。
4. **源码对齐 + 写入锁定 + 自动交付**：
   - 用 `catalog_cli.py show` 读全选中画风 `.md` 与每张镜头卡及对应 `demos/` TSX 源码；
   - 将完整选型及理由写入 `DESIGN_SPEC.md` 的 `Locked Shot Plan (AI Auto-Curated)`；
   - 直接按 `references/pipeline.md` 完成编码、Freesound CC0 音效对齐、双版渲染与独立子代理终检，交付时附上一张简明的「本次 AI 自动选定的统一画风与镜头清单」，方便用户按需局部替换。
