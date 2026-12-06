"""Build unified visual Director Picker (index.html & director-picker.html) combining:
- 201 Visual Styles (100% with verified reference stills)
- 124 Remotion Shot Recipe Cards / 150 variants (100% with live MP4 video previews)

Outputs:
1. <repo>/index.html
2. <repo>/director-picker.html
3. <repo>/skills/video-shotcraft/director-picker.html
"""
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = REPO_ROOT / "skills" / "video-shotcraft"
STYLE_CATALOG = SKILL_ROOT / "assets" / "style-library" / "style-catalog.json"
SHOT_CATALOG = SKILL_ROOT / "gallery" / "api" / "library.json"
UPSTREAM_MEDIA_BASE = "https://vincentwei1021.github.io/video-shotcraft/"

SERIES_NAMES = {
    "AG": "A–G 代码样片",
    "M": "M 动态叙事",
    "K": "K 卡通画风",
    "Z": "Z 中国风",
    "H": "H 现成版式",
    "L": "L Lemo-Opuscar",
    "V": "V mg-styles-15",
    "X": "X code-video",
    "R": "R 视觉参考",
    "O": "O 奥斯卡电影",
}


def build_payload(img_prefix: str):
    cap = json.loads(STYLE_CATALOG.read_text(encoding="utf-8"))
    vsc = json.loads(SHOT_CATALOG.read_text(encoding="utf-8"))

    styles = []
    for e in cap["entries"]:
        rel_img = e["image"].replace("assets/library/", "") if e.get("image") else ""
        styles.append({
            "id": e["id"],
            "name": e["name"],
            "series": e["series"],
            "seriesName": SERIES_NAMES.get(e["series"], e["series"]),
            "category": e.get("category", ""),
            "desc": e.get("description", ""),
            "fit": e.get("fit", ""),
            "tags": e.get("tags", []),
            "img": f"{img_prefix}/{rel_img}" if rel_img else "",
        })

    cat_map = vsc.get("categories", {})
    shots = []
    for c in vsc["cards"]:
        cat = c.get("category", "other")
        cat_zh = cat_map.get(cat, {}).get("zh", cat)
        variants = []
        for s in c.get("styles", []):
            key = s.get("key", "")
            raw_url = (s.get("media") or {}).get("url", "")
            video_url = ""
            if raw_url:
                clean = raw_url.lstrip("./")
                video_url = f"{UPSTREAM_MEDIA_BASE}{clean}"
            if key:
                variants.append({
                    "key": key,
                    "label": s.get("label", key),
                    "desc": s.get("description", ""),
                    "video": video_url,
                })
        if cat == "opening":
            role = "opening"
        elif cat == "transition":
            role = "transition"
        elif cat == "outro":
            role = "outro"
        else:
            role = "mid"
        shots.append({
            "id": c["name"],
            "category": cat,
            "catZh": cat_zh,
            "role": role,
            "summary": c.get("summary", ""),
            "use": c.get("use", ""),
            "duration": c.get("duration", ""),
            "energy": c.get("energy", ""),
            "variants": variants,
        })

    return {
        "series": [{"id": s["id"], "name": SERIES_NAMES.get(s["id"], s["id"]), "count": s.get("count", 0)} for s in cap["series"]],
        "styles": styles,
        "shotCategories": cat_map,
        "shots": shots,
    }


HTML_TEMPLATE = r"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>VibeCoding Animation · 201 实景画风 × 124 动态镜头选镜台</title>
<style>
:root {
  --bg: #0c0f17; --panel: #141926; --panel2: #1b2234; --ink: #eef2ff; --muted: #93a0bd;
  --line: rgba(164, 188, 255, 0.14); --accent: #5b8cff; --accent2: #a78bfa; --ok: #34d399;
  --accent-ink: #070b14; --radius: 14px;
}
:root[data-theme="light"] {
  --bg: #f5f7fb; --panel: #ffffff; --panel2: #edf1f8; --ink: #141926; --muted: #5a657d;
  --line: rgba(20, 30, 60, 0.12); --accent: #1a73e8; --accent2: #7c3aed; --ok: #059669;
  --accent-ink: #ffffff;
}
* { box-sizing: border-box; }
body {
  margin: 0; padding-bottom: 138px; background: var(--bg); color: var(--ink);
  font: 14px/1.55 -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif;
}
a { color: var(--accent); text-decoration: none; }
a:hover { text-decoration: underline; }
.wrap { max-width: 1440px; margin: 0 auto; padding: 0 20px; }
header {
  padding: 20px 0 12px; border-bottom: 1px solid var(--line);
  background: linear-gradient(180deg, rgba(91,140,255,0.08), transparent);
}
.head-row { display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap; }
h1 { margin: 0; font-size: 22px; letter-spacing: -0.02em; display: flex; align-items: center; gap: 10px; }
.badge { font-size: 12px; padding: 2px 9px; border-radius: 999px; background: rgba(91,140,255,0.18); color: var(--accent); font-weight: 600; }
.sub { margin: 4px 0 0; color: var(--muted); font-size: 13px; }
.tabs {
  position: sticky; top: 0; z-index: 20; background: var(--bg);
  border-bottom: 1px solid var(--line); padding: 10px 0;
}
.tab-row { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }
.tab {
  border: 1px solid var(--line); background: var(--panel); color: var(--ink);
  border-radius: 10px; padding: 8px 14px; cursor: pointer; font: inherit; font-weight: 600;
  display: inline-flex; align-items: center; gap: 7px; transition: all .15s;
}
.tab:hover { border-color: var(--accent); }
.tab.active { background: var(--accent); color: var(--accent-ink); border-color: var(--accent); }
.tab .cnt { font-size: 11px; opacity: 0.85; padding: 1px 6px; border-radius: 999px; background: rgba(0,0,0,0.2); }
.tab.active .cnt { background: rgba(255,255,255,0.25); }
.filters {
  display: flex; gap: 8px; flex-wrap: wrap; align-items: center; margin-top: 10px;
}
input[type="search"], input[type="text"], select {
  background: var(--panel); color: var(--ink); border: 1px solid var(--line);
  border-radius: 9px; padding: 7px 12px; font: inherit; outline: none;
}
input[type="search"]:focus, input[type="text"]:focus, select:focus { border-color: var(--accent); }
input[type="search"] { width: min(320px, 100%); }
.chip {
  border: 1px solid var(--line); background: var(--panel2); color: var(--muted);
  border-radius: 999px; padding: 4px 11px; font-size: 12.5px; cursor: pointer; font-family: inherit;
}
.chip.on { background: var(--ink); color: var(--bg); border-color: var(--ink); font-weight: 600; }
.btn {
  border: 1px solid var(--line); background: var(--panel2); color: var(--ink);
  border-radius: 9px; padding: 7px 13px; cursor: pointer; font: inherit; font-weight: 600;
}
.btn.primary { background: linear-gradient(135deg, var(--accent), var(--accent2)); color: #fff; border: none; }
.btn:hover { filter: brightness(1.08); }
.grid {
  display: grid; grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 15px; padding: 18px 0 32px;
}
.card {
  background: var(--panel); border: 1.5px solid var(--line); border-radius: var(--radius);
  overflow: hidden; display: flex; flex-direction: column; transition: border-color .15s, transform .15s;
}
.card:hover { border-color: rgba(91,140,255,0.58); transform: translateY(-1px); }
.card.picked { border-color: var(--ok); box-shadow: 0 0 0 2px rgba(52,211,153,0.22); }
.thumb {
  position: relative; aspect-ratio: 16 / 9; background: #070910; overflow: hidden;
  display: grid; place-items: center;
}
.thumb img, .thumb video {
  width: 100%; height: 100%; object-fit: cover; display: block; cursor: zoom-in;
}
.play-hint {
  position: absolute; right: 9px; bottom: 9px; padding: 3px 9px; border-radius: 999px;
  font-size: 11.5px; font-weight: 600; background: rgba(10,14,24,0.78); color: #eef2ff;
  backdrop-filter: blur(8px); pointer-events: none; transition: opacity .18s;
}
.thumb.playing .play-hint { opacity: 0; }
.pick-pill {
  position: absolute; top: 9px; left: 9px; z-index: 2; border: none; border-radius: 999px;
  padding: 5px 11px; font-size: 12px; font-weight: 700; cursor: pointer;
  background: rgba(10,14,24,0.8); color: #fff; backdrop-filter: blur(8px);
}
.card.picked .pick-pill { background: var(--ok); color: #052216; }
.id-pill {
  position: absolute; top: 9px; right: 9px; z-index: 2; padding: 3px 8px; border-radius: 999px;
  font-size: 11px; font-family: ui-monospace, Consolas, monospace;
  background: rgba(10,14,24,0.78); color: #dce7ff; backdrop-filter: blur(8px);
}
.card-body { padding: 13px 15px 15px; display: flex; flex-direction: column; gap: 7px; flex: 1; }
.card-title { font-size: 15.5px; font-weight: 700; display: flex; align-items: baseline; justify-content: space-between; gap: 8px; }
.card-title code { font-size: 12px; color: var(--accent); font-family: ui-monospace, Consolas, monospace; }
.card-desc { margin: 0; font-size: 13px; color: var(--muted); display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
.card-meta { font-size: 12px; color: var(--muted); display: flex; gap: 6px; flex-wrap: wrap; margin-top: auto; padding-top: 4px; align-items: center; }
.tag { background: var(--panel2); border: 1px solid var(--line); border-radius: 6px; padding: 1px 7px; font-size: 11.5px; }
.vbar { display: flex; gap: 5px; flex-wrap: wrap; margin-top: 2px; }
.vbtn {
  border: 1px solid var(--line); background: var(--panel2); color: var(--muted);
  border-radius: 999px; padding: 2px 9px; font-size: 11.5px; cursor: pointer;
  font-family: ui-monospace, Consolas, monospace;
}
.vbtn.on { background: var(--accent); color: var(--accent-ink); border-color: var(--accent); font-weight: 700; }
.dock {
  position: fixed; left: 0; right: 0; bottom: 0; z-index: 30;
  background: rgba(14,18,30,0.94); backdrop-filter: blur(14px);
  border-top: 1px solid var(--line); padding: 12px 0;
}
:root[data-theme="light"] .dock { background: rgba(255,255,255,0.95); }
.dock-grid { display: flex; gap: 12px; align-items: center; justify-content: space-between; flex-wrap: wrap; }
.slots { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; flex: 1; }
.slot {
  background: var(--panel2); border: 1px solid var(--line); border-radius: 10px;
  padding: 5px 10px; font-size: 12px; max-width: 240px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}
.slot b { color: var(--accent); margin-right: 4px; }
.slot.filled { border-color: rgba(52,211,153,0.5); }
.slot.filled b { color: var(--ok); }
.dock-controls { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
.modal {
  position: fixed; inset: 0; z-index: 50; background: rgba(4,7,14,0.82);
  display: none; place-items: center; padding: 20px;
}
.modal.open { display: grid; }
.modal-box {
  background: var(--panel); border: 1px solid var(--line); border-radius: 16px;
  max-width: 820px; width: 100%; padding: 20px; display: flex; flex-direction: column; gap: 12px;
}
.modal textarea {
  width: 100%; min-height: 280px; background: var(--bg); color: var(--ink);
  border: 1px solid var(--line); border-radius: 10px; padding: 12px;
  font: 13px/1.55 ui-monospace, Consolas, monospace;
}
.lightbox {
  position: fixed; inset: 0; z-index: 60; background: rgba(0,0,0,0.92);
  display: none; flex-direction: column; align-items: center; justify-content: center; gap: 12px; padding: 20px;
}
.lightbox.open { display: flex; }
.lightbox img, .lightbox video { max-width: 90vw; max-height: 76vh; border-radius: 10px; background: #000; }
.lb-actions { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; justify-content: center; }
.empty { grid-column: 1 / -1; text-align: center; padding: 48px 0; color: var(--muted); }
</style>
</head>
<body>
<header>
  <div class="wrap">
    <div class="head-row">
      <div>
        <h1>🎬 VibeCoding Animation <span class="badge">201 实景画风 × 124 动态镜头卡</span></h1>
        <p class="sub">全开源可视化导演选镜台：201 种 100% 实景静帧画风 × 124 张 Remotion 镜头配方卡（150 条内置动态视频预览，悬停播放、点击全屏）。支持「人工勾选锁定」与「AI 自动统一画风与动画」双模式，AI 内一句话即可调用。</p>
      </div>
      <div style="display:flex;gap:8px;align-items:center">
        <a class="btn" href="https://github.com/dengouxiong-source/vibecoding-animation" target="_blank">⭐ GitHub 仓库</a>
        <button class="btn" id="themeBtn">🌗 亮/暗切换</button>
      </div>
    </div>
  </div>
</header>

<div class="tabs">
  <div class="wrap">
    <div class="tab-row" id="tabRow">
      <button class="tab active" data-tab="style">🎨 1. 视觉画风 <span class="cnt" id="cnt-style">201</span></button>
      <button class="tab" data-tab="opening">🎬 2. 开场镜头 <span class="cnt" id="cnt-opening">11</span></button>
      <button class="tab" data-tab="mid">🎥 3. 中段运镜与展示 <span class="cnt" id="cnt-mid">92</span></button>
      <button class="tab" data-tab="transition">⚡ 4. 转场方式 <span class="cnt" id="cnt-transition">15</span></button>
      <button class="tab" data-tab="outro">🏁 5. 收尾定版 <span class="cnt" id="cnt-outro">6</span></button>
    </div>
    <div class="filters">
      <input type="search" id="searchInput" placeholder="搜索编号、卡名、中文效果关键词（如 水墨 / 粒子 / card-stack / whip-pan）">
      <div id="subFilters" style="display:flex;gap:6px;flex-wrap:wrap;align-items:center"></div>
    </div>
  </div>
</div>

<div class="wrap">
  <div class="grid" id="grid"></div>
</div>

<div class="dock">
  <div class="wrap">
    <div class="dock-grid">
      <div class="slots" id="slots"></div>
      <div class="dock-controls">
        <input type="text" id="topicInput" placeholder="片子主题（如 Gemini 宣传片）" style="width:185px">
        <select id="durSelect">
          <option value="15秒">15 秒</option>
          <option value="20秒" selected>20 秒</option>
          <option value="30秒">30 秒</option>
          <option value="45秒">45 秒</option>
        </select>
        <select id="ratioSelect">
          <option value="16:9 1080P (1920x1080)" selected>16:9 1080P</option>
          <option value="9:16 竖屏 (1080x1920)">9:16 竖屏</option>
          <option value="1:1 方形 (1080x1080)">1:1 方形</option>
        </select>
        <button class="btn" id="clearBtn">清空</button>
        <button class="btn" id="autoExportBtn" title="只需填写主题，让 AI 自动选定一套统一画风与协调动画">🤖 导出 AI 自动指令</button>
        <button class="btn primary" id="exportBtn">📋 导出人工锁定指令</button>
      </div>
    </div>
  </div>
</div>

<div class="modal" id="exportModal">
  <div class="modal-box">
    <div style="display:flex;justify-content:space-between;align-items:center">
      <h2 style="margin:0;font-size:18px">📋 已锁定的导演配方指令（直接发给 AI 即可按配方制作）</h2>
      <button class="btn" id="closeModal">关闭</button>
    </div>
    <textarea id="exportText" readonly></textarea>
    <div style="display:flex;justify-content:flex-end;gap:8px">
      <button class="btn primary" id="copyBtn">一键复制到剪贴板</button>
    </div>
  </div>
</div>

<div class="lightbox" id="lightbox">
  <img id="lbImg" src="" alt="" style="display:none">
  <video id="lbVid" controls autoplay loop playsinline style="display:none"></video>
  <div id="lbCap" style="color:#eef2ff;font-size:14px;max-width:860px;text-align:center"></div>
  <div class="lb-actions">
    <button class="btn primary" id="lbPickBtn" style="display:none">+ 选用此镜头</button>
    <button class="btn" id="lbClose">关闭预览</button>
  </div>
</div>

<script id="CATALOG_DATA" type="application/json">__PAYLOAD_JSON__</script>
<script>
const DATA = JSON.parse(document.getElementById('CATALOG_DATA').textContent);
const state = {
  tab: 'style',
  q: '',
  series: 'ALL',
  midCat: 'ALL',
  activeVariant: {}, // shot.id -> variant index
  picked: {
    style: null,
    narrative: null,
    opening: null,
    mid: [],
    transition: null,
    outro: null,
  },
};

let videoObserver = null;
const elGrid = document.getElementById('grid');
const elSub = document.getElementById('subFilters');
const elSlots = document.getElementById('slots');
const elSearch = document.getElementById('searchInput');

document.getElementById('cnt-style').textContent = DATA.styles.length;
document.getElementById('cnt-opening').textContent = DATA.shots.filter(s => s.role === 'opening').length;
document.getElementById('cnt-mid').textContent = DATA.shots.filter(s => s.role === 'mid').length;
document.getElementById('cnt-transition').textContent = DATA.shots.filter(s => s.role === 'transition').length;
document.getElementById('cnt-outro').textContent = DATA.shots.filter(s => s.role === 'outro').length;

function esc(s) {
  return String(s || '').replace(/[&<>"']/g, m => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[m]));
}

function getActiveVariant(shot) {
  const idx = state.activeVariant[shot.id] || 0;
  return (shot.variants && shot.variants[idx]) || { key: shot.id, label: shot.id, video: '' };
}

function shotSpecLabel(shot) {
  const v = getActiveVariant(shot);
  return v.key && v.key !== shot.id ? `${shot.id} · ${v.key}` : shot.id;
}

function renderSubFilters() {
  if (state.tab === 'style') {
    const chips = [
      `<button class="chip ${state.series === 'ALL' ? 'on' : ''}" data-series="ALL">全部系列 (${DATA.styles.length})</button>`,
      ...DATA.series.map(s => `<button class="chip ${state.series === s.id ? 'on' : ''}" data-series="${s.id}">${esc(s.name)} (${s.count})</button>`),
    ];
    elSub.innerHTML = chips.join('');
    elSub.querySelectorAll('[data-series]').forEach(b => b.onclick = () => { state.series = b.dataset.series; render(); });
  } else if (state.tab === 'mid') {
    const midCats = ['camera', 'ui-entrance', 'interaction', 'data', 'typography', 'effects', 'rhythm'];
    const chips = [
      `<button class="chip ${state.midCat === 'ALL' ? 'on' : ''}" data-mcat="ALL">全部中段分类</button>`,
      ...midCats.map(c => {
        const zh = (DATA.shotCategories[c] && DATA.shotCategories[c].zh) || c;
        const cnt = DATA.shots.filter(s => s.category === c).length;
        return `<button class="chip ${state.midCat === c ? 'on' : ''}" data-mcat="${c}">${esc(zh)} (${cnt})</button>`;
      })
    ];
    elSub.innerHTML = chips.join('');
    elSub.querySelectorAll('[data-mcat]').forEach(b => b.onclick = () => { state.midCat = b.dataset.mcat; render(); });
  } else {
    elSub.innerHTML = '<span style="color:var(--muted);font-size:12.5px">💡 鼠标悬停卡片即可自动播放动态样片 · 点击视频全屏查看 · 点击左上角「选用」锁定</span>';
  }
}

function toggleStyle(item) {
  if (item.series === 'M') {
    state.picked.narrative = (state.picked.narrative && state.picked.narrative.id === item.id) ? null : item;
  } else {
    state.picked.style = (state.picked.style && state.picked.style.id === item.id) ? null : item;
  }
  render();
}

function toggleShot(shot) {
  const role = shot.role;
  const spec = { id: shot.id, label: shotSpecLabel(shot) };
  if (role === 'mid') {
    const idx = state.picked.mid.findIndex(x => x.id === shot.id);
    if (idx >= 0) state.picked.mid.splice(idx, 1);
    else state.picked.mid.push(spec);
  } else {
    state.picked[role] = (state.picked[role] && state.picked[role].id === shot.id) ? null : spec;
  }
  render();
}

function openImgLightbox(src, cap) {
  const lb = document.getElementById('lightbox');
  const img = document.getElementById('lbImg');
  const vid = document.getElementById('lbVid');
  const pickBtn = document.getElementById('lbPickBtn');
  vid.pause(); vid.removeAttribute('src'); vid.style.display = 'none';
  pickBtn.style.display = 'none';
  img.src = src; img.style.display = 'block';
  document.getElementById('lbCap').textContent = cap;
  lb.classList.add('open');
}

function openVideoLightbox(shot) {
  const v = getActiveVariant(shot);
  const lb = document.getElementById('lightbox');
  const img = document.getElementById('lbImg');
  const vid = document.getElementById('lbVid');
  const pickBtn = document.getElementById('lbPickBtn');
  img.style.display = 'none';
  vid.src = v.video;
  vid.style.display = 'block';
  vid.currentTime = 0;
  vid.play().catch(() => {});
  document.getElementById('lbCap').textContent = `${shotSpecLabel(shot)} — ${v.desc || shot.summary}`;
  const isPicked = shot.role === 'mid'
    ? state.picked.mid.some(x => x.id === shot.id)
    : (state.picked[shot.role] && state.picked[shot.role].id === shot.id);
  pickBtn.style.display = 'inline-block';
  pickBtn.textContent = isPicked ? '✓ 已锁定（点击取消）' : '+ 锁定此镜头';
  pickBtn.onclick = () => {
    toggleShot(shot);
    const nowPicked = shot.role === 'mid'
      ? state.picked.mid.some(x => x.id === shot.id)
      : (state.picked[shot.role] && state.picked[shot.role].id === shot.id);
    pickBtn.textContent = nowPicked ? '✓ 已锁定（点击取消）' : '+ 锁定此镜头';
  };
  lb.classList.add('open');
}

function closeLightbox() {
  const lb = document.getElementById('lightbox');
  const vid = document.getElementById('lbVid');
  vid.pause();
  vid.removeAttribute('src');
  vid.load();
  lb.classList.remove('open');
}

function bindLazyVideos() {
  if (videoObserver) videoObserver.disconnect();
  const vids = elGrid.querySelectorAll('video[data-src]');
  const hydrate = (v) => {
    if (!v.dataset.loaded && v.dataset.src) {
      v.dataset.loaded = '1';
      v.src = v.dataset.src;
    }
  };
  if ('IntersectionObserver' in window) {
    videoObserver = new IntersectionObserver((entries) => {
      entries.forEach(en => {
        if (en.isIntersecting) {
          hydrate(en.target);
          videoObserver.unobserve(en.target);
        }
      });
    }, { rootMargin: '220px' });
    vids.forEach(v => videoObserver.observe(v));
  } else {
    vids.forEach(hydrate);
  }
}

function renderGrid() {
  const terms = state.q.trim().toLowerCase().split(/\s+/).filter(Boolean);
  if (state.tab === 'style') {
    let rows = DATA.styles;
    if (state.series !== 'ALL') rows = rows.filter(r => r.series === state.series);
    if (terms.length) {
      rows = rows.filter(r => {
        const hay = `${r.id} ${r.name} ${r.seriesName} ${r.category} ${r.desc} ${r.fit} ${(r.tags||[]).join(' ')}`.toLowerCase();
        return terms.every(t => hay.includes(t));
      });
    }
    if (!rows.length) { elGrid.innerHTML = '<div class="empty">没有匹配的画风，换个关键词试试</div>'; return; }
    elGrid.innerHTML = rows.map(r => {
      const isPicked = (state.picked.style && state.picked.style.id === r.id) || (state.picked.narrative && state.picked.narrative.id === r.id);
      const pillLabel = r.series === 'M' ? (isPicked ? '✓ 已选叙事' : '+ 设为叙事骨架') : (isPicked ? '✓ 已选画风' : '+ 设为主画风');
      return `<article class="card ${isPicked ? 'picked' : ''}">
        <div class="thumb">
          <img loading="lazy" src="${esc(r.img)}" alt="${esc(r.name)}" data-zoom="${esc(r.img)}" data-cap="${esc(r.id + ' ' + r.name + ' — ' + r.desc)}">
          <button class="pick-pill" data-pick-style="${esc(r.id)}">${pillLabel}</button>
          <span class="id-pill">${esc(r.id)} · ${esc(r.series)}</span>
        </div>
        <div class="card-body">
          <div class="card-title"><span>${esc(r.name)}</span><code>${esc(r.category)}</code></div>
          <p class="card-desc">${esc(r.desc || '点击查看大图，查看完整视觉提示词。')}</p>
          <div class="card-meta">
            ${r.fit ? `<span class="tag">适用：${esc(r.fit)}</span>` : ''}
            ${(r.tags || []).slice(0, 3).map(t => `<span class="tag">#${esc(t)}</span>`).join('')}
          </div>
        </div>
      </article>`;
    }).join('');
    elGrid.querySelectorAll('[data-pick-style]').forEach(btn => {
      btn.onclick = (e) => { e.stopPropagation(); toggleStyle(DATA.styles.find(x => x.id === btn.dataset.pickStyle)); };
    });
    elGrid.querySelectorAll('[data-zoom]').forEach(img => {
      img.onclick = () => openImgLightbox(img.dataset.zoom, img.dataset.cap);
    });
  } else {
    let rows = DATA.shots.filter(s => s.role === state.tab);
    if (state.tab === 'mid' && state.midCat !== 'ALL') rows = rows.filter(s => s.category === state.midCat);
    if (terms.length) {
      rows = rows.filter(s => {
        const vkeys = (s.variants || []).map(v => v.key).join(' ');
        const hay = `${s.id} ${s.catZh} ${s.category} ${s.summary} ${s.use} ${vkeys}`.toLowerCase();
        return terms.every(t => hay.includes(t));
      });
    }
    if (!rows.length) { elGrid.innerHTML = '<div class="empty">没有匹配的镜头卡，换个关键词试试</div>'; return; }
    elGrid.innerHTML = rows.map(s => {
      const isPicked = s.role === 'mid'
        ? state.picked.mid.some(x => x.id === s.id)
        : (state.picked[s.role] && state.picked[s.role].id === s.id);
      const vIdx = state.activeVariant[s.id] || 0;
      const v = getActiveVariant(s);
      const previewUrl = v.video ? `${v.video}#t=1.2` : '';
      return `<article class="card ${isPicked ? 'picked' : ''}" data-shot-card="${esc(s.id)}">
        <div class="thumb" data-open-vid="${esc(s.id)}">
          ${previewUrl ? `<video muted loop playsinline preload="metadata" data-src="${esc(previewUrl)}"></video>` : ''}
          <button class="pick-pill" data-pick-shot="${esc(s.id)}">${isPicked ? '✓ 已锁定' : '+ 选用'}</button>
          <span class="id-pill">${esc(s.catZh)}</span>
          <span class="play-hint">▶ 悬停播放 · 点击放大</span>
        </div>
        <div class="card-body">
          <div class="card-title"><code style="font-size:14px">${esc(s.id)}</code>${s.duration ? `<span class="tag">⏱ ${esc(s.duration.split('（')[0])}</span>` : ''}</div>
          ${s.variants.length > 1 ? `<div class="vbar">${s.variants.map((vv, idx) => `<button class="vbtn ${idx === vIdx ? 'on' : ''}" data-var-shot="${esc(s.id)}" data-var-idx="${idx}">${esc(vv.key)}</button>`).join('')}</div>` : ''}
          <p class="card-desc" style="color:var(--ink)">${esc(v.desc || s.summary)}</p>
          ${s.use ? `<p class="card-desc" style="-webkit-line-clamp:2">适用：${esc(s.use)}</p>` : ''}
        </div>
      </article>`;
    }).join('');

    elGrid.querySelectorAll('[data-pick-shot]').forEach(btn => {
      btn.onclick = (e) => { e.stopPropagation(); toggleShot(DATA.shots.find(x => x.id === btn.dataset.pickShot)); };
    });
    elGrid.querySelectorAll('[data-open-vid]').forEach(box => {
      const shot = DATA.shots.find(x => x.id === box.dataset.openVid);
      const vid = box.querySelector('video');
      box.onclick = () => openVideoLightbox(shot);
      if (vid) {
        box.onmouseenter = () => {
          if (!vid.dataset.loaded && vid.dataset.src) { vid.dataset.loaded = '1'; vid.src = vid.dataset.src; }
          box.classList.add('playing');
          vid.currentTime = 0;
          vid.play().catch(() => {});
        };
        box.onmouseleave = () => {
          box.classList.remove('playing');
          vid.pause();
        };
      }
    });
    elGrid.querySelectorAll('[data-var-shot]').forEach(btn => {
      btn.onclick = (e) => {
        e.stopPropagation();
        const sid = btn.dataset.varShot;
        state.activeVariant[sid] = Number(btn.dataset.varIdx);
        // If already picked, keep picked label in sync with newly selected variant
        const shot = DATA.shots.find(x => x.id === sid);
        if (shot) {
          if (shot.role === 'mid') {
            const hit = state.picked.mid.find(x => x.id === sid);
            if (hit) hit.label = shotSpecLabel(shot);
          } else if (state.picked[shot.role] && state.picked[shot.role].id === sid) {
            state.picked[shot.role].label = shotSpecLabel(shot);
          }
        }
        render();
      };
    });
    bindLazyVideos();
  }
}

function renderDock() {
  const p = state.picked;
  const items = [
    { k: '画风', v: p.style ? `${p.style.id} ${p.style.name}` : '未选（可选）', on: !!p.style },
    { k: '开场', v: p.opening ? p.opening.label : '未选', on: !!p.opening },
    { k: '中段', v: p.mid.length ? p.mid.map(x => x.label).join(' + ') : '未选', on: p.mid.length > 0 },
    { k: '转场', v: p.transition ? p.transition.label : '未选', on: !!p.transition },
    { k: '收尾', v: p.outro ? p.outro.label : '未选', on: !!p.outro },
  ];
  elSlots.innerHTML = items.map(it => `<div class="slot ${it.on ? 'filled' : ''}" title="${esc(it.v)}"><b>${it.k}:</b>${esc(it.v)}</div>`).join('');
}

function buildPrompt() {
  const p = state.picked;
  const topic = document.getElementById('topicInput').value.trim() || '我的产品宣传片';
  const dur = document.getElementById('durSelect').value;
  const ratio = document.getElementById('ratioSelect').value;
  const lines = [
    `请使用 video-shotcraft 插件（人工选择模式），严格按以下我锁定的导演配方制作一支 Remotion 短片（严禁擅自更换我选定的画风、开场、中段运镜、转场或收尾）：`,
    ``,
    `- **主题**：${topic}`,
    `- **规格**：${dur}，${ratio}，30fps，带 Freesound CC0 音效与 BGM（同时交付无 BGM 版）`,
    `- **主视觉画风（Style）**：${p.style ? `${p.style.id} ${p.style.name}（series: ${p.style.series}）` : '由产品自身品牌色板派生'}`,
    ...(p.narrative ? [`- **整片叙事模板**：${p.narrative.id} ${p.narrative.name}`] : []),
    `- **1. 开场镜头（Opening）**：${p.opening ? p.opening.label : '请结合画风向我推荐 3 个候选项后再开工'}`,
    `- **2. 中段运镜与核心展示（Mid-Section）**：${p.mid.length ? p.mid.map(x => x.label).join(' → ') : '请结合主题向我推荐后再开工'}`,
    `- **3. 镜头间转场（Transitions）**：${p.transition ? p.transition.label : 'shot-transitions · flash-cut'}`,
    `- **4. 收尾镜头（Outro）**：${p.outro ? p.outro.label : 'outro-group-photo-launch'}`,
    ``,
    `请先用 scripts/catalog_cli.py show 完整读取上述每个画风提示词与镜头配方卡及其 demos/ 参考源码，写入 DESIGN_SPEC.md 锁定，再实现 Remotion 工程、渲染 MP4 并完成独立终检。`,
  ];
  return lines.join('\n');
}

function buildAutoPrompt() {
  const topic = document.getElementById('topicInput').value.trim() || '我的产品宣传片';
  const dur = document.getElementById('durSelect').value;
  const ratio = document.getElementById('ratioSelect').value;
  return `请使用 video-shotcraft 的「AI 自动选择模式」，帮我制作一支 ${dur}、${ratio}（30fps）的「${topic}」Remotion 动画短片：请根据主题自动从 201 画风库中锁定 1 套全片统一的主画风，并从 124 张镜头卡中编排协调的开场、中段运镜、统一转场与收尾（写入 DESIGN_SPEC.md 并读取真实 demo 源码），配 Freesound CC0 音效，直接渲染成片（含无 BGM 版）并完成独立终检。`;
}

function render() {
  renderSubFilters();
  renderGrid();
  renderDock();
}

document.getElementById('tabRow').querySelectorAll('.tab').forEach(btn => {
  btn.onclick = () => {
    document.getElementById('tabRow').querySelectorAll('.tab').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    state.tab = btn.dataset.tab;
    render();
  };
});
elSearch.oninput = () => { state.q = elSearch.value; renderGrid(); };
document.getElementById('clearBtn').onclick = () => {
  state.picked = { style: null, narrative: null, opening: null, mid: [], transition: null, outro: null };
  render();
};
document.getElementById('exportBtn').onclick = () => {
  document.querySelector('#exportModal h2').textContent = '📋 人工锁定导演配方指令（直接发给 AI 即可按配方制作）';
  document.getElementById('exportText').value = buildPrompt();
  document.getElementById('exportModal').classList.add('open');
};
document.getElementById('autoExportBtn').onclick = () => {
  document.querySelector('#exportModal h2').textContent = '🤖 AI 自动选择模式 · 一句话指令（直接发给 AI 即可自动统一画风与动画）';
  document.getElementById('exportText').value = buildAutoPrompt();
  document.getElementById('exportModal').classList.add('open');
};
document.getElementById('closeModal').onclick = () => document.getElementById('exportModal').classList.remove('open');
document.getElementById('copyBtn').onclick = async () => {
  const txt = document.getElementById('exportText').value;
  try { await navigator.clipboard.writeText(txt); } catch { document.getElementById('exportText').select(); document.execCommand('copy'); }
  document.getElementById('copyBtn').textContent = '✓ 已复制！直接粘贴给 AI';
  setTimeout(() => document.getElementById('copyBtn').textContent = '一键复制到剪贴板', 1800);
};
document.getElementById('lbClose').onclick = closeLightbox;
document.getElementById('lightbox').onclick = (e) => { if (e.target.id === 'lightbox') closeLightbox(); };
document.getElementById('themeBtn').onclick = () => {
  const cur = document.documentElement.getAttribute('data-theme');
  document.documentElement.setAttribute('data-theme', cur === 'light' ? 'dark' : 'light');
};

render();
</script>
</body>
</html>
"""


def write_picker(out_path: Path, img_prefix: str):
    payload = build_payload(img_prefix)
    raw_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    html = HTML_TEMPLATE.replace("__PAYLOAD_JSON__", raw_json)
    out_path.write_text(html, encoding="utf-8")
    total_vids = sum(len(s["variants"]) for s in payload["shots"])
    print(f"Wrote {out_path} ({len(html):,} bytes, styles={len(payload['styles'])}, shots={len(payload['shots'])}, videos={total_vids})")


if __name__ == "__main__":
    write_picker(REPO_ROOT / "index.html", "skills/video-shotcraft/assets/style-library/library")
    write_picker(REPO_ROOT / "director-picker.html", "skills/video-shotcraft/assets/style-library/library")
    write_picker(SKILL_ROOT / "director-picker.html", "assets/style-library/library")
