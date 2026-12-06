"""Build unified offline visual Director Picker (director-picker.html) combining:
- 341 Visual Styles + 196 reference stills (from code-animation-prompts)
- 124 Remotion Shot Recipe Cards / 150 shots (from video-shotcraft)

Outputs:
1. <repo>/director-picker.html
2. <repo>/skills/video-shotcraft/director-picker.html
Both work 100% offline via file:// in Chrome/Edge with zero backend required.
"""
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = REPO_ROOT / "skills" / "video-shotcraft"
STYLE_CATALOG = SKILL_ROOT / "assets" / "style-library" / "style-catalog.json"
SHOT_CATALOG = SKILL_ROOT / "gallery" / "api" / "library.json"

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
        style_keys = [s.get("key", "") for s in c.get("styles", []) if s.get("key")]
        # Group into 4 Director roles: opening / mid / transition / outro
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
            "variants": style_keys,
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
<title>VibeCoding Animation · 341 画风 × 124 镜头卡离线选镜台</title>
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
  display: grid; grid-template-columns: repeat(auto-fill, minmax(310px, 1fr));
  gap: 14px; padding: 18px 0 32px;
}
.card {
  background: var(--panel); border: 1.5px solid var(--line); border-radius: var(--radius);
  overflow: hidden; display: flex; flex-direction: column; transition: border-color .15s, transform .15s;
}
.card:hover { border-color: rgba(91,140,255,0.55); transform: translateY(-1px); }
.card.picked { border-color: var(--ok); box-shadow: 0 0 0 2px rgba(52,211,153,0.22); }
.thumb {
  position: relative; aspect-ratio: 16 / 9; background: #070910; overflow: hidden;
  display: grid; place-items: center;
}
.thumb img { width: 100%; height: 100%; object-fit: cover; cursor: zoom-in; display: block; }
.thumb .ph {
  padding: 16px; text-align: center; width: 100%; height: 100%; display: flex;
  flex-direction: column; justify-content: center; align-items: center;
  background: radial-gradient(circle at 30% 20%, rgba(91,140,255,0.16), transparent 65%), var(--panel2);
}
.ph-id { font-size: 26px; font-weight: 800; letter-spacing: -0.02em; color: var(--accent); }
.ph-sub { font-size: 12px; color: var(--muted); margin-top: 4px; }
.pick-pill {
  position: absolute; top: 9px; left: 9px; border: none; border-radius: 999px;
  padding: 5px 11px; font-size: 12px; font-weight: 700; cursor: pointer;
  background: rgba(10,14,24,0.78); color: #fff; backdrop-filter: blur(8px);
}
.card.picked .pick-pill { background: var(--ok); color: #052216; }
.id-pill {
  position: absolute; top: 9px; right: 9px; padding: 3px 8px; border-radius: 999px;
  font-size: 11px; font-family: ui-monospace, Consolas, monospace;
  background: rgba(10,14,24,0.75); color: #dce7ff;
}
.card-body { padding: 13px 15px 15px; display: flex; flex-direction: column; gap: 7px; flex: 1; }
.card-title { font-size: 15.5px; font-weight: 700; display: flex; align-items: baseline; justify-content: space-between; gap: 8px; }
.card-title code { font-size: 12px; color: var(--accent); font-family: ui-monospace, Consolas, monospace; }
.card-desc { margin: 0; font-size: 13px; color: var(--muted); display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
.card-meta { font-size: 12px; color: var(--muted); display: flex; gap: 6px; flex-wrap: wrap; margin-top: auto; padding-top: 4px; }
.tag { background: var(--panel2); border: 1px solid var(--line); border-radius: 6px; padding: 1px 7px; font-size: 11.5px; }
.shot-card-head {
  padding: 13px 15px 8px; display: flex; justify-content: space-between; align-items: center; gap: 8px;
  border-bottom: 1px solid var(--line); background: rgba(91,140,255,0.04);
}
.shot-card-head .pick-inline {
  border: 1px solid var(--line); background: var(--panel2); color: var(--ink);
  border-radius: 999px; padding: 4px 11px; font-size: 12px; font-weight: 700; cursor: pointer;
}
.card.picked .shot-card-head .pick-inline { background: var(--ok); color: #052216; border-color: var(--ok); }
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
  position: fixed; inset: 0; z-index: 60; background: rgba(0,0,0,0.9);
  display: none; flex-direction: column; align-items: center; justify-content: center; gap: 12px; padding: 20px;
}
.lightbox.open { display: flex; }
.lightbox img { max-width: 92vw; max-height: 78vh; border-radius: 10px; }
.empty { grid-column: 1 / -1; text-align: center; padding: 48px 0; color: var(--muted); }
</style>
</head>
<body>
<header>
  <div class="wrap">
    <div class="head-row">
      <div>
        <h1>🎬 VibeCoding Animation <span class="badge">341 画风 × 124 镜头卡</span></h1>
        <p class="sub">全开源离线导演选镜台：融合 <b>video-shotcraft</b>（Remotion 镜头配方）与 <b>code-animation-prompts</b>（341 种画风与 196 张实景静帧）。勾选后一键复制指令给 AI，零随机出片。</p>
      </div>
      <div style="display:flex;gap:8px;align-items:center">
        <a class="btn" href="https://vincentwei1021.github.io/video-shotcraft/" target="_blank">▶ 在线看 150 条动态样片</a>
        <button class="btn" id="themeBtn">🌗 亮/暗切换</button>
      </div>
    </div>
  </div>
</header>

<div class="tabs">
  <div class="wrap">
    <div class="tab-row" id="tabRow">
      <button class="tab active" data-tab="style">🎨 1. 视觉画风 <span class="cnt" id="cnt-style">341</span></button>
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
        <button class="btn primary" id="exportBtn">📋 导出导演指令给 AI</button>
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
  <img id="lbImg" src="" alt="">
  <div id="lbCap" style="color:#eef2ff;font-size:14px"></div>
  <button class="btn" id="lbClose">关闭大图</button>
</div>

<script id="CATALOG_DATA" type="application/json">__PAYLOAD_JSON__</script>
<script>
const DATA = JSON.parse(document.getElementById('CATALOG_DATA').textContent);
const state = {
  tab: 'style',
  q: '',
  series: 'ALL',
  onlyImg: false,
  midCat: 'ALL',
  picked: {
    style: null,       // single visual style ID
    narrative: null,   // optional M-series narrative ID
    opening: null,     // single shot ID
    mid: [],           // multi shot IDs
    transition: null,  // single shot ID
    outro: null,       // single shot ID
  },
};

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

function renderSubFilters() {
  if (state.tab === 'style') {
    const chips = [
      `<button class="chip ${state.series === 'ALL' ? 'on' : ''}" data-series="ALL">全部系列 (${DATA.styles.length})</button>`,
      ...DATA.series.map(s => `<button class="chip ${state.series === s.id ? 'on' : ''}" data-series="${s.id}">${esc(s.name)} (${s.count})</button>`),
      `<button class="chip ${state.onlyImg ? 'on' : ''}" data-img="toggle">🖼 仅看有静帧 (196)</button>`
    ];
    elSub.innerHTML = chips.join('');
    elSub.querySelectorAll('[data-series]').forEach(b => b.onclick = () => { state.series = b.dataset.series; render(); });
    elSub.querySelector('[data-img]').onclick = () => { state.onlyImg = !state.onlyImg; render(); };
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
    elSub.innerHTML = '<span style="color:var(--muted);font-size:12.5px">点击卡片上的「选用」即可锁定到下方导演配方栏</span>';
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

function toggleShot(item) {
  const role = item.role;
  if (role === 'mid') {
    const idx = state.picked.mid.findIndex(x => x.id === item.id);
    if (idx >= 0) state.picked.mid.splice(idx, 1);
    else state.picked.mid.push(item);
  } else {
    state.picked[role] = (state.picked[role] && state.picked[role].id === item.id) ? null : item;
  }
  render();
}

function renderGrid() {
  const terms = state.q.trim().toLowerCase().split(/\s+/).filter(Boolean);
  if (state.tab === 'style') {
    let rows = DATA.styles;
    if (state.series !== 'ALL') rows = rows.filter(r => r.series === state.series);
    if (state.onlyImg) rows = rows.filter(r => r.img);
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
      return `<article class="card ${isPicked ? 'picked' : ''}" data-sid="${esc(r.id)}">
        <div class="thumb">
          ${r.img
            ? `<img loading="lazy" src="${esc(r.img)}" alt="${esc(r.name)}" data-zoom="${esc(r.img)}" data-cap="${esc(r.id + ' ' + r.name + ' — ' + r.desc)}">`
            : `<div class="ph"><div class="ph-id">${esc(r.id)}</div><div class="ph-sub">${esc(r.seriesName)} · 文字提示词参考</div></div>`
          }
          <button class="pick-pill" data-pick-style="${esc(r.id)}">${pillLabel}</button>
          <span class="id-pill">${esc(r.id)} · ${esc(r.series)}</span>
        </div>
        <div class="card-body">
          <div class="card-title"><span>${esc(r.name)}</span><code>${esc(r.category)}</code></div>
          <p class="card-desc">${esc(r.desc || '查看提示词文件了解详细视觉做法与构图规范。')}</p>
          <div class="card-meta">
            ${r.fit ? `<span class="tag">适用：${esc(r.fit)}</span>` : ''}
            ${(r.tags || []).slice(0, 3).map(t => `<span class="tag">#${esc(t)}</span>`).join('')}
          </div>
        </div>
      </article>`;
    }).join('');
    elGrid.querySelectorAll('[data-pick-style]').forEach(btn => {
      btn.onclick = () => toggleStyle(DATA.styles.find(x => x.id === btn.dataset.pickStyle));
    });
    elGrid.querySelectorAll('[data-zoom]').forEach(img => {
      img.onclick = () => {
        document.getElementById('lbImg').src = img.dataset.zoom;
        document.getElementById('lbCap').textContent = img.dataset.cap;
        document.getElementById('lightbox').classList.add('open');
      };
    });
  } else {
    let rows = DATA.shots.filter(s => s.role === state.tab);
    if (state.tab === 'mid' && state.midCat !== 'ALL') rows = rows.filter(s => s.category === state.midCat);
    if (terms.length) {
      rows = rows.filter(s => {
        const hay = `${s.id} ${s.catZh} ${s.category} ${s.summary} ${s.use} ${(s.variants||[]).join(' ')}`.toLowerCase();
        return terms.every(t => hay.includes(t));
      });
    }
    if (!rows.length) { elGrid.innerHTML = '<div class="empty">没有匹配的镜头卡，换个关键词试试</div>'; return; }
    elGrid.innerHTML = rows.map(s => {
      const isPicked = s.role === 'mid'
        ? state.picked.mid.some(x => x.id === s.id)
        : (state.picked[s.role] && state.picked[s.role].id === s.id);
      return `<article class="card ${isPicked ? 'picked' : ''}">
        <div class="shot-card-head">
          <div>
            <code style="font-size:13.5px;font-weight:700;color:var(--accent)">${esc(s.id)}</code>
            <span class="tag" style="margin-left:6px">${esc(s.catZh)}</span>
          </div>
          <button class="pick-inline" data-pick-shot="${esc(s.id)}">${isPicked ? '✓ 已锁定' : '+ 选用'}</button>
        </div>
        <div class="card-body">
          <p class="card-desc" style="-webkit-line-clamp:4;color:var(--ink)">${esc(s.summary)}</p>
          ${s.use ? `<p class="card-desc" style="-webkit-line-clamp:2">适用：${esc(s.use)}</p>` : ''}
          <div class="card-meta">
            ${s.duration ? `<span class="tag">⏱ ${esc(s.duration.split('（')[0])}</span>` : ''}
            ${s.variants.length > 1 ? `<span class="tag">变体：${esc(s.variants.join(' / '))}</span>` : ''}
            <a class="tag" href="https://vincentwei1021.github.io/video-shotcraft/#${encodeURIComponent(s.id)}" target="_blank">▶ 样片</a>
          </div>
        </div>
      </article>`;
    }).join('');
    elGrid.querySelectorAll('[data-pick-shot]').forEach(btn => {
      btn.onclick = () => toggleShot(DATA.shots.find(x => x.id === btn.dataset.pickShot));
    });
  }
}

function renderDock() {
  const p = state.picked;
  const items = [
    { k: '画风', v: p.style ? `${p.style.id} ${p.style.name}` : '未选（可选）', on: !!p.style },
    { k: '叙事', v: p.narrative ? `${p.narrative.id} ${p.narrative.name}` : '默认弧线', on: !!p.narrative },
    { k: '开场', v: p.opening ? p.opening.id : '未选', on: !!p.opening },
    { k: '中段', v: p.mid.length ? p.mid.map(x => x.id).join(' + ') : '未选', on: p.mid.length > 0 },
    { k: '转场', v: p.transition ? p.transition.id : '未选', on: !!p.transition },
    { k: '收尾', v: p.outro ? p.outro.id : '未选', on: !!p.outro },
  ];
  elSlots.innerHTML = items.map(it => `<div class="slot ${it.on ? 'filled' : ''}" title="${esc(it.v)}"><b>${it.k}:</b>${esc(it.v)}</div>`).join('');
}

function buildPrompt() {
  const p = state.picked;
  const topic = document.getElementById('topicInput').value.trim() || '我的产品宣传片';
  const dur = document.getElementById('durSelect').value;
  const ratio = document.getElementById('ratioSelect').value;
  const lines = [
    `请使用 video-shotcraft 插件，严格按以下我锁定的导演配方制作一支 Remotion 短片（严禁擅自更换我选定的画风、开场、中段运镜、转场或收尾）：`,
    ``,
    `- **主题**：${topic}`,
    `- **规格**：${dur}，${ratio}，30fps，带 Freesound CC0 音效与 BGM（同时交付无 BGM 版）`,
    `- **主视觉画风（Style）**：${p.style ? `${p.style.id} ${p.style.name}（series: ${p.style.series}）` : '由产品自身品牌色板派生'}`,
    ...(p.narrative ? [`- **整片叙事模板**：${p.narrative.id} ${p.narrative.name}`] : []),
    `- **1. 开场镜头（Opening）**：${p.opening ? p.opening.id : '请结合画风向我推荐 3 个候选项后再开工'}`,
    `- **2. 中段运镜与核心展示（Mid-Section）**：${p.mid.length ? p.mid.map(x => x.id).join(' → ') : '请结合主题向我推荐后再开工'}`,
    `- **3. 镜头间转场（Transitions）**：${p.transition ? p.transition.id : 'shot-transitions · flash-cut'}`,
    `- **4. 收尾镜头（Outro）**：${p.outro ? p.outro.id : 'outro-group-photo-launch'}`,
    ``,
    `请先用 scripts/catalog_cli.py show 完整读取上述每个画风提示词与镜头配方卡及其 demos/ 参考源码，写入 DESIGN_SPEC.md 锁定，再实现 Remotion 工程、渲染 MP4 并完成独立终检。`,
  ];
  return lines.join('\n');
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
  document.getElementById('exportText').value = buildPrompt();
  document.getElementById('exportModal').classList.add('open');
};
document.getElementById('closeModal').onclick = () => document.getElementById('exportModal').classList.remove('open');
document.getElementById('copyBtn').onclick = async () => {
  const txt = document.getElementById('exportText').value;
  try { await navigator.clipboard.writeText(txt); } catch { document.getElementById('exportText').select(); document.execCommand('copy'); }
  document.getElementById('copyBtn').textContent = '✓ 已复制！直接粘贴给 AI';
  setTimeout(() => document.getElementById('copyBtn').textContent = '一键复制到剪贴板', 1800);
};
document.getElementById('lbClose').onclick = () => document.getElementById('lightbox').classList.remove('open');
document.getElementById('lightbox').onclick = (e) => { if (e.target.id === 'lightbox') e.target.classList.remove('open'); };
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
    # Safely escape </script> if any prompt description contains it
    raw_json = json.dumps(payload, ensure_ascii=False).replace("</", "<\\/")
    html = HTML_TEMPLATE.replace("__PAYLOAD_JSON__", raw_json)
    out_path.write_text(html, encoding="utf-8")
    print(f"Wrote {out_path} ({len(html):,} bytes, styles={len(payload['styles'])}, shots={len(payload['shots'])})")


if __name__ == "__main__":
    write_picker(REPO_ROOT / "index.html", "skills/video-shotcraft/assets/style-library/library")
    write_picker(REPO_ROOT / "director-picker.html", "skills/video-shotcraft/assets/style-library/library")
    write_picker(SKILL_ROOT / "director-picker.html", "assets/style-library/library")
