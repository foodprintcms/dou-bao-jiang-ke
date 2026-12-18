#!/usr/bin/env python3
"""Regenerate the 豆包講課 GitHub Pages mirror (interactive edition).

Source of truth inside this repo: tracks/<id>.md
  # <title>
  - 日期：YYYY-MM-DD
  - 時長：M:SS
  - Label：a、b、c
  - 音檔：https://aka.doubaocdn.com/s/XXXX   (plain URL, no ?cb=1)
  <description>

Outputs (all derived, safe to regenerate):
  index.html            interactive jukebox: search, category tabs,
                        label chips (multi-select), sorting, cards,
                        one persistent spacious bottom player with queue;
                        default sort is newest collected first (trackId desc)
  index.md              agent index: categories first, then labels,
                        then every lecture (full URLs only)
  llms.txt              every public URL, full URLs only
  categories/<slug>.md  one agent index per category
  labels/<slug>.md      one agent index per label
  tracks/<id>.html      per-lecture page (player + toolbar)
  tracks/<id>.md        rewritten with 分類 + 網頁版 lines added;
                        title/date/duration/labels/audio/description
                        are preserved verbatim

Audio rules (do not break): every page that plays audio carries
<meta name="referrer" content="no-referrer"> and referrerpolicy=
"no-referrer" on audio/download elements, because the Doubao CDN
(aka.doubaocdn.com) returns 403 when a Referer is sent. Player and
download links use "<audioUrl>?cb=1"; Markdown keeps the plain URL.
Private state (listened / like / resume / play count) is never read
here and never published; playback position on the public site lives
only in the visitor's own localStorage.

Usage: python3 generate_mirror.py   (run from this directory)
"""

import html
import json
import re
import shutil
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BASE = "https://foodprintcms.github.io/dou-bao-jiang-ke/"

CATEGORIES = [
    ("trust-verification", "信任、驗證與權限",
     "點樣逐步放手俾 agent：權限邊界、verification、evals 同安全架構。"),
    ("methodology-workflow", "方法論與工作流",
     "點設計同管理 agent 嘅工作方式：派工、協作、review 同成果定義。"),
    ("platforms-tools", "平台與工具",
     "Claude、Muse、Antigravity、GrokBot、OpenAB 等平台同工具嘅落地用法。"),
    ("deep-teaching", "深入教學與實作",
     "跟住做得到嘅長教學、直播實作同 FAQ 入門。"),
    ("people-cases", "人物與案例",
     "Lauren Tan、Felix Rieseberg、Alexandr Wang 等人物訪談同真實案例。"),
    ("industry-trends", "產業生態與趨勢",
     "AWS re:Invent、夥伴生態、資本同產業格局嘅觀察。"),
]
CAT_NAME = {slug: name for slug, name, _ in CATEGORIES}

# Category assignment is derived from each track's labels (plus a small
# people/cases override for named-person lectures whose labels do not
# carry the person's name). Every track must land in >= 1 category;
# the generator fails loudly otherwise.
TRUST_LABELS = {
    "安全設計", "agent 權限", "安全架構", "AI agent 安全", "權限架構",
    "least privilege", "信任機制", "evals", "AI agent 信任",
    "權限與信任", "AI 安全", "trust ladder", "verification", "驗證",
    "bot 身份", "治理", "安全", "Agent 安全", "身分", "核准閘門",
    "Credential Broker",
}
METHOD_LABELS = {
    "軟件工程", "Software Factory", "agent workflow", "AI agent workflow",
    "AI 工作流程", "Prompt 技巧", "PR Review", "PRism Review",
    "Agent 協作", "Outcome Engineering", "架構設計", "研發團隊", "pstack",
    "Agent 工作法", "批判思考", "Code Review", "Orchestrator",
    "Floor Control", "Conductor Mode", "Outer Layer",
}
PLATFORM_LABELS = {
    "Muse", "OpenAB", "openab-sb", "MCP", "Antigravity",
    "Google Antigravity", "GrokBot", "Grok Bot", "Claude", "Claude Code",
    "Anthropic", "Hermes", "Devin", "Threads API", "Custom Connector",
    "CI", "Tart", "Rex", "OAB Connect", "oab-client", "排程", "Hook",
    "long polling", "Muse AI", "Meta Muse", "Muse Charm", "Robinhood",
    "Managed Agents", "AI 編程", "Claude Tag", "AI coworker", "終端機",
    "Kiro", "Kiro Crew", "Kiro Memory", "OpenAB 共享記憶",
    "HTML", "cfdrop", "Cloudflare", "Netlify", "公開發布", "IAM",
    "Credential Broker", "Connector", "ACP", "auth-proxy",
    "Gated Passthrough", "openab-shepherd", "nearpush", "Web Push",
    "Apple Watch", "實測",
}
DEEP_LABELS = {"深入教學", "直播實作", "FAQ"}
INDUSTRY_LABELS = {
    "產業觀察", "AWS", "re:Invent", "Marketplace", "夥伴生態", "趨勢",
    "現代化", "資料", "開源", "GTA", "香港花生", "Cognition",
}
PEOPLE_LABELS = {"Lauren Tan", "Addy Osmani"}
PEOPLE_OVERRIDE_IDS = {6, 12, 17, 21, 22, 24}


def categories_for(track):
    labels = set(track["labels"])
    cats = []
    title = track["title"].lower()
    if labels & TRUST_LABELS or any(
            k in title for k in ("verification", "信任", "權限", "安全")):
        cats.append("trust-verification")
    if labels & METHOD_LABELS:
        cats.append("methodology-workflow")
    if labels & PLATFORM_LABELS:
        cats.append("platforms-tools")
    if labels & DEEP_LABELS:
        cats.append("deep-teaching")
    if labels & PEOPLE_LABELS or track["id"] in PEOPLE_OVERRIDE_IDS:
        cats.append("people-cases")
    if labels & INDUSTRY_LABELS:
        cats.append("industry-trends")
    return cats


# English slugs for Chinese / mixed labels; anything else is slugified
# from its ASCII form. Collisions (e.g. "AI Agent" vs "AI agent") get a
# deterministic -2, -3 suffix ordered by count desc, then name.
LABEL_SLUGS = {
    "閱讀筆記": "reading-notes", "安全設計": "security-design",
    "軟件工程": "software-engineering", "深入教學": "deep-teaching-label",
    "bot 身份": "bot-identity", "終端機": "terminal",
    "架構設計": "architecture-design", "研發團隊": "engineering-teams",
    "直播實作": "live-build", "AI 編程": "ai-coding",
    "Agent 協作": "agent-collaboration", "產業觀察": "industry-observation",
    "排程": "scheduling", "agent 權限": "agent-permissions",
    "安全架構": "security-architecture",
    "AI agent 安全": "ai-agent-security",
    "權限架構": "permissions-architecture", "信任機制": "trust-mechanism",
    "AI agent 信任": "ai-agent-trust", "權限與信任": "permissions-trust",
    "香港花生": "hong-kong-buzz", "AI 工作流程": "ai-workflow",
    "Prompt 技巧": "prompt-tips", "AI 安全": "ai-security",
    "開源": "open-source", "夥伴生態": "partner-ecosystem",
    "趨勢": "trends", "現代化": "modernization", "資料": "data",
    "驗證": "verification-zh", "治理": "governance", "解讀": "reading",
    "公開發布": "public-publishing", "批判思考": "critical-thinking",
    "身分": "identity", "安全": "security", "實測": "hands-on-testing",
    "Agent 工作法": "agent-work-practice", "Agent 安全": "agent-security",
    "核准閘門": "approval-gate",
}


def slugify(label):
    if label in LABEL_SLUGS:
        return LABEL_SLUGS[label]
    slug = re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")
    return slug or "label"


def assign_label_slugs(counter):
    ordered = sorted(counter.items(), key=lambda kv: (-kv[1], kv[0].lower(), kv[0]))
    used, out = set(), {}
    for label, _count in ordered:
        base = slugify(label)
        slug, n = base, 2
        while slug in used:
            slug = f"{base}-{n}"
            n += 1
        used.add(slug)
        out[label] = slug
    return out


def parse_track(path):
    text = path.read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", text, re.M).group(1).strip()
    date = re.search(r"^- 日期：(.+)$", text, re.M).group(1).strip()
    duration = re.search(r"^- 時長：(.+)$", text, re.M).group(1).strip()
    labels_raw = re.search(r"^- Label：(.+)$", text, re.M).group(1).strip()
    audio = re.search(r"^- 音檔：(\S+)$", text, re.M).group(1).strip()
    labels = [x.strip() for x in labels_raw.split("、") if x.strip()]
    # Description = everything after the metadata block, preserved
    # verbatim. The 分類 / 網頁版 lines this generator adds are part of
    # the metadata block, so regeneration is idempotent.
    desc = re.split(r"\n\s*\n", text, maxsplit=2)[-1].strip()
    parts = duration.split(":")
    seconds = int(parts[0]) * 60 + int(parts[1]) if len(parts) == 2 else 0
    return {
        "id": int(path.stem), "title": title, "date": date,
        "duration": duration, "durationSec": seconds,
        "labels": labels, "audioUrl": audio, "description": desc,
    }


def load_tracks():
    tracks = [parse_track(p) for p in (ROOT / "tracks").glob("*.md")]
    for t in tracks:
        t["cats"] = categories_for(t)
        if not t["cats"]:
            raise SystemExit(f"track {t['id']} ({t['title']}) has no category; "
                             "extend the label rules in generate_mirror.py")
    # Default everywhere: newest collected first (highest trackId first),
    # NOT lecture date. index.md / categories / labels / llms.txt and the
    # index page's default sort all follow this order.
    tracks.sort(key=lambda t: t["id"], reverse=True)
    return tracks


def esc(s):
    return html.escape(s, quote=True)


def track_md(t):
    cats = "、".join(CAT_NAME[c] for c in t["cats"])
    return (
        f"# {t['title']}\n\n"
        f"- 日期：{t['date']}\n"
        f"- 時長：{t['duration']}\n"
        f"- Label：{'、'.join(t['labels'])}\n"
        f"- 分類：{cats}\n"
        f"- 音檔：{t['audioUrl']}\n"
        f"- 網頁版：{BASE}tracks/{t['id']}.html\n\n"
        f"{t['description']}\n"
    )


def lecture_md_block(t):
    return (
        f"## {t['title']}\n\n"
        f"- 編號: #{t['id']}\n"
        f"- 日期: {t['date']}\n"
        f"- 時長: {t['duration']}\n"
        f"- 分類: {'、'.join(CAT_NAME[c] for c in t['cats'])}\n"
        f"- Labels: {', '.join(t['labels'])}\n"
        f"- HTML: {BASE}tracks/{t['id']}.html\n"
        f"- Markdown: {BASE}tracks/{t['id']}.md\n"
        f"- MP3: {t['audioUrl']}\n\n"
        f"{t['description']}\n"
    )


CSS = """
:root{--bg:#fdf3f7;--surface:#fff;--surface-alt:#ffe7f0;--text:#472233;--dim:#96677c;--border:#f3c9da;--accent:#d6336c;--accent-deep:#b02357;--plum:#5c2140;--pink:#ffb3cd;--radius:16px}
@media(prefers-color-scheme:dark){:root{--bg:#22101d;--surface:#33182b;--surface-alt:#452036;--text:#fbe9f1;--dim:#c99bb2;--border:#5a2c46;--accent:#f06292;--accent-deep:#f48fb1;--plum:#2e1428;--pink:#f48fb1}}
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,'PingFang HK','PingFang TC','Microsoft JhengHei',sans-serif;background:var(--bg);color:var(--text);line-height:1.6}
h1,h2{font-family:'Songti TC','PMingLiU',serif;line-height:1.35}
a{color:var(--accent-deep)}button{font:inherit;cursor:pointer;min-height:40px}
header{background:linear-gradient(135deg,var(--plum),#8a2a52);color:#fff5f9}header .wrap{padding:26px 16px 22px}
.wrap{max-width:1000px;margin:0 auto;padding:0 16px}
.kicker{font-size:12px;font-weight:700;letter-spacing:.16em;color:var(--pink);margin:0}
header h1{font-size:28px;margin:8px 0 6px}header p.lead{color:#f6d9e6;margin:0;max-width:680px}
main{padding:16px 0 460px}
@media(min-width:720px){main{padding-bottom:380px}}
.toolbar{display:flex;gap:8px}
.toolbar input{flex:1;min-width:0;border:0;border-radius:999px;padding:11px 16px;font-size:15px;background:var(--surface);color:var(--text);box-shadow:inset 0 0 0 1px var(--border)}
.toolbar select{border:0;border-radius:999px;padding:10px 12px;background:var(--surface);color:var(--text);box-shadow:inset 0 0 0 1px var(--border);font-size:14px;font-weight:600}
.flabel{font-size:13px;font-weight:700;color:var(--dim);margin:16px 0 0}
.tabs,.chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.tab{border:0;border-radius:999px;padding:8px 16px;font-size:14px;font-weight:700;background:var(--surface);color:var(--dim);box-shadow:inset 0 0 0 1px var(--border)}
.tab[aria-pressed="true"]{background:var(--plum);color:#fff;box-shadow:none}
.chip{border:0;border-radius:999px;padding:5px 13px;font-size:14px;font-weight:600;background:var(--surface);color:var(--dim);box-shadow:inset 0 0 0 1px var(--border)}
.chip[aria-pressed="true"]{background:var(--accent);color:#fff;box-shadow:none}
.chip.more{color:var(--accent-deep);font-weight:700}
.count{color:var(--dim);font-size:14px;margin:16px 0 0}
.grid{display:grid;grid-template-columns:1fr;gap:12px;margin-top:12px}
@media(min-width:720px){.grid{grid-template-columns:1fr 1fr}}
.card{background:var(--surface);border-radius:var(--radius);box-shadow:0 1px 3px rgba(92,33,64,.08),inset 0 0 0 1px var(--border);overflow:hidden;display:flex;flex-direction:column}
.card.playing{box-shadow:0 0 0 2px var(--accent),0 4px 14px rgba(214,51,108,.18)}
.card .body{padding:14px 16px 16px;display:flex;flex-direction:column;gap:8px;flex:1}
.card h2{font-size:18px;margin:0}.card h2 a{color:var(--text);text-decoration:none}
.meta{color:var(--dim);font-size:13px;margin:0}
.card p.lead{margin:0;font-size:14.5px;display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}
.tags{display:flex;flex-wrap:wrap;gap:5px}
.tag{border:0;border-radius:999px;padding:2px 10px;font-size:12.5px;font-weight:600;background:var(--surface-alt);color:var(--accent-deep);min-height:26px}
.tag.cat{background:var(--plum);color:#ffe7f0}
.btnrow{display:flex;flex-wrap:wrap;gap:6px;margin-top:auto;padding-top:6px}
.btn{border:0;border-radius:999px;padding:7px 14px;font-size:13.5px;font-weight:700;background:var(--surface);color:var(--text);box-shadow:inset 0 0 0 1px var(--border);text-decoration:none;display:inline-flex;align-items:center}
.btn.primary{background:var(--accent);color:#fff;box-shadow:none}
.empty{background:var(--surface);border-radius:var(--radius);padding:28px 20px;text-align:center;color:var(--dim);margin-top:12px;box-shadow:inset 0 0 0 1px var(--border)}
#toast{position:fixed;left:50%;top:16px;transform:translateX(-50%) translateY(-12px);background:var(--plum);color:#fff;padding:11px 20px;border-radius:999px;font-size:14px;font-weight:600;opacity:0;pointer-events:none;transition:opacity .25s,transform .25s;z-index:60;max-width:92vw;text-align:center;box-shadow:0 6px 20px rgba(92,33,64,.35)}
#toast.show{opacity:1;transform:translateX(-50%) translateY(0)}
footer{color:var(--dim);font-size:13.5px;margin-top:28px}
/* Spacious player (深入學習 style): status line, full title, meta,
   big seek + time/percent/remaining, next-track line, labelled
   controls >=44px, speed chips. Never the old cramped one-line bar. */
#playerbar{position:fixed;left:0;right:0;bottom:0;z-index:50;background:var(--plum);color:#fff5f9;box-shadow:0 -6px 24px rgba(92,33,64,.4);padding:14px 16px calc(14px + env(safe-area-inset-bottom))}
#playerbar[hidden]{display:none}
#playerbar .inner{max-width:1000px;margin:0 auto}
#nowstatus{color:var(--pink);font-size:13px;font-weight:700;letter-spacing:.02em}
#nowtitle{font-weight:700;font-size:17px;line-height:1.45;margin-top:2px;overflow-wrap:anywhere}
#nowmeta{color:#f0c4d8;font-size:13px;margin-top:2px;overflow-wrap:anywhere}
#nextline{color:#f0c4d8;font-size:13px;margin-top:6px;overflow-wrap:anywhere}
#nowerror{color:#ffd7e6;background:rgba(214,51,108,.35);border-radius:10px;padding:8px 12px;font-size:13.5px;font-weight:600;margin-top:8px}
#nowerror[hidden]{display:none}
.seekrow{margin-top:8px}
#seek{width:100%;accent-color:var(--accent);height:36px;margin:0}
#ptime{font-size:13.5px;color:#f6d9e6;font-variant-numeric:tabular-nums;margin-top:2px}
.prow{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:10px}
.pbtn{border:0;border-radius:999px;background:rgba(255,255,255,.16);color:#fff;font-weight:700;padding:11px 16px;font-size:14.5px;min-height:44px}
.pbtn.main{background:var(--accent);font-size:16px;padding:12px 24px;min-height:48px}
.speedrow{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-top:10px}
.speedrow .slabel{color:#f0c4d8;font-size:13px;font-weight:700;margin-right:2px}
.speedchip{border:0;border-radius:999px;background:rgba(255,255,255,.14);color:#fff;font-weight:700;padding:9px 14px;font-size:14px;min-height:40px}
.speedchip[aria-pressed="true"]{background:var(--accent);color:#fff}
.playerbox{background:var(--plum);color:#fff5f9;border-radius:var(--radius);padding:16px;margin:14px 0;box-shadow:0 6px 20px rgba(92,33,64,.25)}
.playerbox #tstatus{color:var(--pink);font-size:13px;font-weight:700}
.playerbox #ttitle{font-weight:700;font-size:17px;line-height:1.45;margin-top:2px;overflow-wrap:anywhere}
.playerbox #tmeta{color:#f0c4d8;font-size:13px;margin-top:2px;overflow-wrap:anywhere}
.playerbox #terror{color:#ffd7e6;background:rgba(214,51,108,.35);border-radius:10px;padding:8px 12px;font-size:13.5px;font-weight:600;margin-top:8px}
.playerbox #terror[hidden]{display:none}
.playerbox #tseek{width:100%;accent-color:var(--accent);height:36px;margin:8px 0 0}
.playerbox #tptime{font-size:13.5px;color:#f6d9e6;font-variant-numeric:tabular-nums;margin-top:2px}
article.lecture{max-width:760px;margin:0 auto}
article.lecture h1{font-size:26px;margin:10px 0 8px}
article.lecture audio{width:100%;margin:12px 0}
.toolbar2{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0}
"""

# Pure filter/sort logic first (no DOM), so it can be unit-tested in
# Node by extracting this script; DOM wiring is guarded at the end.
INDEX_JS = r"""
var BASE = "https://foodprintcms.github.io/dou-bao-jiang-ke/";
function trackSearchText(t) {
  return (t.title + " " + t.description + " " + t.labels.join(" ") + " " +
    t.cats.map(function (c) { return CAT_NAMES[c] || c; }).join(" ")).toLowerCase();
}
function filterTracks(tracks, state) {
  var q = (state.q || "").trim().toLowerCase();
  var out = tracks.filter(function (t) {
    if (state.cat && state.cat !== "all" && t.cats.indexOf(state.cat) < 0) return false;
    for (var i = 0; i < state.labels.length; i++) {
      if (t.labels.indexOf(state.labels[i]) < 0) return false;
    }
    if (q && trackSearchText(t).indexOf(q) < 0) return false;
    return true;
  });
  var by = {
    // Default: newest collected first (trackId desc), not lecture date.
    "new": function (a, b) { return b.id - a.id; },
    "old": function (a, b) { return a.id - b.id; },
    "dateNew": function (a, b) { return b.date.localeCompare(a.date) || b.id - a.id; },
    "dateOld": function (a, b) { return a.date.localeCompare(b.date) || a.id - b.id; },
    "title": function (a, b) { return a.title.localeCompare(b.title, "zh-Hant"); },
    "long": function (a, b) { return b.durationSec - a.durationSec || b.id - a.id; },
    "short": function (a, b) { return a.durationSec - b.durationSec || b.id - a.id; }
  };
  out.sort(by[state.sort] || by["new"]);
  return out;
}
function fmtTime(sec) {
  if (!isFinite(sec) || sec < 0) sec = 0;
  var m = Math.floor(sec / 60), s = Math.floor(sec % 60);
  return m + ":" + (s < 10 ? "0" : "") + s;
}
function audioSrc(t) {
  return t.audioUrl + (t.audioUrl.indexOf("?") >= 0 ? "&" : "?") + "cb=1";
}
"""

INDEX_DOM_JS = r"""
if (typeof document !== "undefined") {
  var state = { q: "", cat: "all", labels: [], sort: "new" };
  var showAllLabels = false;
  var queue = [], currentId = null;
  var audio = document.getElementById("audio");
  var els = {};
  ["q", "sort", "cats", "labels", "count", "grid", "empty", "clear2",
   "toast", "playerbar", "nowstatus", "nowtitle", "nowmeta", "nextline",
   "nowerror", "playpause", "prev", "next", "restart",
   "back15", "fwd15", "seek", "ptime"].forEach(function (id) {
    els[id] = document.getElementById(id);
  });
  var speedChips = Array.prototype.slice.call(
    document.querySelectorAll("[data-speed]"));
  var speedRate = 1;
  function setSpeed(rate, save) {
    speedRate = rate || 1;
    audio.playbackRate = speedRate;
    speedChips.forEach(function (chip) {
      chip.setAttribute("aria-pressed",
        parseFloat(chip.getAttribute("data-speed")) === speedRate ? "true" : "false");
    });
    if (save) {
      try { localStorage.setItem("dbjk-speed", String(speedRate)); } catch (e) {}
    }
  }
  speedChips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      setSpeed(parseFloat(chip.getAttribute("data-speed")) || 1, true);
    });
  });
  try {
    var savedSpeed0 = parseFloat(localStorage.getItem("dbjk-speed") || "1");
    if (savedSpeed0) setSpeed(savedSpeed0, false);
  } catch (e) { setSpeed(1, false); }
  var byId = {};
  TRACKS.forEach(function (t) { byId[t.id] = t; });
  var labelCounts = {};
  TRACKS.forEach(function (t) {
    t.labels.forEach(function (l) { labelCounts[l] = (labelCounts[l] || 0) + 1; });
  });
  var allLabels = Object.keys(labelCounts).sort(function (a, b) {
    return labelCounts[b] - labelCounts[a] || a.localeCompare(b, "zh-Hant");
  });

  // Deep links: ?q= / ?cat=<slug> / ?label=<label> (repeatable)
  try {
    var params = new URLSearchParams(location.search);
    if (params.get("q")) { state.q = params.get("q"); els.q.value = state.q; }
    if (params.get("cat") && CAT_NAMES[params.get("cat")]) state.cat = params.get("cat");
    params.getAll("label").forEach(function (l) {
      if (labelCounts[l] && state.labels.indexOf(l) < 0) state.labels.push(l);
    });
    if (state.labels.some(function (l) { return labelCounts[l] < 2; })) showAllLabels = true;
  } catch (e) { /* file:// or old browser: ignore */ }

  var toastTimer = null;
  function toast(msg) {
    els.toast.textContent = msg;
    els.toast.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { els.toast.classList.remove("show"); }, 2600);
  }
  function copyText(text, okMsg) {
    function done() { toast(okMsg); }
    function fallback() {
      var ta = document.createElement("textarea");
      ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
      document.body.appendChild(ta); ta.select();
      try { document.execCommand("copy"); done(); }
      catch (e) { toast("複製唔到，連結係：" + text); }
      ta.remove();
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, fallback);
    } else fallback();
  }
  function shareTrack(t) {
    var url = BASE + "tracks/" + t.id + ".html";
    if (navigator.share) {
      navigator.share({ title: t.title, text: t.title, url: url })
        .catch(function (e) { if (!e || e.name !== "AbortError") copyText(url, "已複製課程連結 🌸"); });
    } else copyText(url, "已複製課程連結 🌸");
  }
  function downloadTrack(t) {
    toast("下載緊 MP3…");
    fetch(audioSrc(t), { referrerPolicy: "no-referrer" })
      .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.blob(); })
      .then(function (blob) {
        var a = document.createElement("a");
        a.href = URL.createObjectURL(blob);
        a.download = t.title.replace(/[\\/:*?"<>|]/g, " ").slice(0, 80) + ".mp3";
        document.body.appendChild(a); a.click(); a.remove();
        setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
        toast("下載完成 🌸");
      })
      .catch(function () {
        toast("直接下載唔到，幫你開原檔，喺嗰邊另存");
        window.open(audioSrc(t), "_blank", "noopener,noreferrer");
      });
  }

  /* ---------- persistent player ---------- */
  function posKey(id) { return "dbjk-pos-" + id; }
  function savePos() {
    if (!currentId) return;
    try {
      if (audio.currentTime > 1 && (!audio.duration || audio.currentTime < audio.duration - 3)) {
        localStorage.setItem(posKey(currentId), String(audio.currentTime));
      } else localStorage.removeItem(posKey(currentId));
      localStorage.setItem("dbjk-last", JSON.stringify({ id: currentId, pos: audio.currentTime || 0 }));
    } catch (e) { /* private mode */ }
  }
  function loadPos(id) {
    try { return parseFloat(localStorage.getItem(posKey(id)) || "0") || 0; }
    catch (e) { return 0; }
  }
  var lastSave = 0;
  function updateTime() {
    var t = currentId ? byId[currentId] : null;
    var total = audio.duration && isFinite(audio.duration)
      ? audio.duration : (t ? t.durationSec : 0);
    var cur = audio.currentTime || 0;
    if (total > 0) els.seek.value = String(Math.round(cur / total * 1000));
    var pct = total > 0 ? Math.round(cur / total * 100) : 0;
    els.ptime.textContent = "本課 " + fmtTime(cur) + " / 總時長 " + fmtTime(total) +
      " · " + pct + "% · 剩餘 " + fmtTime(Math.max(0, total - cur));
  }
  function updatePlayerUI() {
    var t = currentId ? byId[currentId] : null;
    els.playerbar.hidden = !t;
    if (!t) return;
    els.nowtitle.textContent = t.title;
    var qi = queue.indexOf(currentId);
    els.nowstatus.textContent = (audio.paused
      ? "已暫停，會記住位置" : "播放中") +
      (qi >= 0 ? " · 清單第 " + (qi + 1) + "/" + queue.length + " 課" : "");
    els.nowmeta.textContent = t.date + " · " +
      t.cats.map(function (c) { return CAT_NAMES[c] || c; }).join("、") +
      (t.labels.length ? " · " + t.labels.join("、") : "");
    var nxt = qi >= 0 && qi < queue.length - 1 ? byId[queue[qi + 1]] : null;
    els.nextline.textContent = nxt ? "下一課：" + nxt.title : "下一課：冇（清單最後一課）";
    updateTime();
    els.playpause.textContent = audio.paused ? "▶ 播放" : "⏸ 暫停";
    els.playpause.setAttribute("aria-label", audio.paused ? "播放" : "暫停");
    document.querySelectorAll("[data-play]").forEach(function (btn) {
      var id = Number(btn.getAttribute("data-play"));
      var active = id === currentId && !audio.paused;
      btn.textContent = active ? "⏸ 暫停" : "▶ 播放";
      btn.setAttribute("aria-label", (active ? "暫停 " : "播放 ") + (byId[id] ? byId[id].title : ""));
    });
    document.querySelectorAll(".card[data-id]").forEach(function (card) {
      card.classList.toggle("playing", Number(card.getAttribute("data-id")) === currentId);
    });
    if ("mediaSession" in navigator && t) {
      try {
        navigator.mediaSession.metadata = new MediaMetadata({ title: t.title, artist: "豆包講課" });
      } catch (e) { /* ignore */ }
    }
  }
  function playTrack(id, queueIds) {
    if (queueIds && queueIds.length) queue = queueIds.slice();
    if (currentId === id && audio.src) {
      if (audio.paused) audio.play().catch(function () { toast("播放唔到，試吓下載或者開課程頁"); });
      else audio.pause();
      return;
    }
    savePos();
    currentId = id;
    var t = byId[id];
    els.nowerror.hidden = true;
    audio.src = audioSrc(t);
    audio.playbackRate = speedRate;
    var resume = loadPos(id);
    var onMeta = function () {
      audio.removeEventListener("loadedmetadata", onMeta);
      if (resume > 1 && audio.duration && resume < audio.duration - 3) {
        audio.currentTime = resume;
        toast("由 " + fmtTime(resume) + " 續播 🌸");
      }
    };
    audio.addEventListener("loadedmetadata", onMeta);
    audio.play().catch(function () { toast("播放唔到，試吓下載或者開課程頁"); });
    updatePlayerUI();
  }
  function step(dir) {
    if (!currentId || !queue.length) return;
    var i = queue.indexOf(currentId) + dir;
    if (i < 0 || i >= queue.length) { toast(dir < 0 ? "已經係清單第一課" : "已經係清單最後一課"); return; }
    playTrack(queue[i], queue);
  }
  els.playpause.addEventListener("click", function () { if (currentId) playTrack(currentId, queue); });
  els.prev.addEventListener("click", function () { step(-1); });
  els.next.addEventListener("click", function () { step(1); });
  els.restart.addEventListener("click", function () { audio.currentTime = 0; updateTime(); });
  els.back15.addEventListener("click", function () { audio.currentTime = Math.max(0, audio.currentTime - 15); updateTime(); });
  els.fwd15.addEventListener("click", function () { audio.currentTime = Math.min(audio.duration || 1e9, audio.currentTime + 15); updateTime(); });
  els.seek.addEventListener("input", function () {
    if (audio.duration) audio.currentTime = audio.duration * Number(els.seek.value) / 1000;
    updateTime();
  });
  audio.addEventListener("timeupdate", function () {
    updateTime();
    var now = Date.now();
    if (now - lastSave > 4000) { lastSave = now; savePos(); }
  });
  audio.addEventListener("loadedmetadata", function () {
    audio.playbackRate = speedRate;
    updateTime();
  });
  audio.addEventListener("play", updatePlayerUI);
  audio.addEventListener("pause", function () { savePos(); updatePlayerUI(); });
  audio.addEventListener("ended", function () {
    try { localStorage.removeItem(posKey(currentId)); } catch (e) {}
    var i = queue.indexOf(currentId);
    if (i >= 0 && i < queue.length - 1) playTrack(queue[i + 1], queue);
    else { toast("播放清單播完喇 🌸"); updatePlayerUI(); }
  });
  audio.addEventListener("error", function () {
    if (!currentId) return;
    els.nowerror.hidden = false;
    els.nowerror.textContent = "⚠ 呢課暫時播放唔到（音檔載入失敗），試吓下載 MP3 或者開課程頁再試。";
    toast("呢課暫時播放唔到，試吓下載 MP3 或者開課程頁");
    updatePlayerUI();
  });
  window.addEventListener("pagehide", savePos);
  document.addEventListener("visibilitychange", function () { if (document.hidden) savePos(); });
  if ("mediaSession" in navigator) {
    try {
      navigator.mediaSession.setActionHandler("play", function () { audio.play(); });
      navigator.mediaSession.setActionHandler("pause", function () { audio.pause(); });
      navigator.mediaSession.setActionHandler("previoustrack", function () { step(-1); });
      navigator.mediaSession.setActionHandler("nexttrack", function () { step(1); });
    } catch (e) { /* ignore */ }
  }
  // Restore last track paused (no autoplay) so 續播 is one tap away.
  try {
    var last = JSON.parse(localStorage.getItem("dbjk-last") || "null");
    if (last && byId[last.id] && loadPos(last.id) > 1) {
      currentId = last.id;
      queue = filterTracks(TRACKS, state).map(function (t) { return t.id; });
      if (queue.indexOf(currentId) < 0) queue = [currentId];
      audio.src = audioSrc(byId[currentId]);
      audio.preload = "metadata";
      var restorePos = loadPos(currentId);
      audio.addEventListener("loadedmetadata", function once() {
        audio.removeEventListener("loadedmetadata", once);
        if (audio.duration && restorePos < audio.duration - 3) audio.currentTime = restorePos;
      });
    }
  } catch (e) { /* ignore */ }

  /* ---------- filters + cards ---------- */
  function renderCats() {
    els.cats.innerHTML = "";
    var defs = [{ slug: "all", name: "全部", count: TRACKS.length }].concat(
      CATS.map(function (c) {
        return { slug: c.slug, name: c.name,
                 count: TRACKS.filter(function (t) { return t.cats.indexOf(c.slug) >= 0; }).length };
      }));
    defs.forEach(function (d) {
      var b = document.createElement("button");
      b.type = "button"; b.className = "tab";
      b.textContent = d.name + "（" + d.count + "）";
      b.setAttribute("aria-pressed", state.cat === d.slug ? "true" : "false");
      b.addEventListener("click", function () { state.cat = d.slug; render(); });
      els.cats.appendChild(b);
    });
  }
  function renderLabels() {
    els.labels.innerHTML = "";
    var visible = showAllLabels ? allLabels
      : allLabels.filter(function (l) { return labelCounts[l] >= 2 || state.labels.indexOf(l) >= 0; });
    visible.forEach(function (l) {
      var b = document.createElement("button");
      b.type = "button"; b.className = "chip";
      b.textContent = l + "（" + labelCounts[l] + "）";
      b.setAttribute("aria-pressed", state.labels.indexOf(l) >= 0 ? "true" : "false");
      b.addEventListener("click", function () { toggleLabel(l); });
      els.labels.appendChild(b);
    });
    var more = document.createElement("button");
    more.type = "button"; more.className = "chip more";
    more.textContent = showAllLabels ? "收起 Label" : "顯示全部 " + allLabels.length + " 個 Label";
    more.addEventListener("click", function () { showAllLabels = !showAllLabels; renderLabels(); });
    els.labels.appendChild(more);
    if (state.labels.length) {
      var clear = document.createElement("button");
      clear.type = "button"; clear.className = "chip more";
      clear.textContent = "清除 Label 篩選";
      clear.addEventListener("click", function () { state.labels = []; render(); });
      els.labels.appendChild(clear);
    }
  }
  function toggleLabel(l) {
    var i = state.labels.indexOf(l);
    if (i >= 0) state.labels.splice(i, 1); else state.labels.push(l);
    render();
  }
  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }
  function render() {
    renderCats(); renderLabels();
    var list = filterTracks(TRACKS, state);
    els.count.textContent = "顯示 " + list.length + " / " + TRACKS.length + " 課" +
      (state.cat !== "all" ? " · 分類：" + CAT_NAMES[state.cat] : "") +
      (state.labels.length ? " · Label：" + state.labels.join("、") : "");
    els.empty.hidden = list.length > 0;
    els.grid.innerHTML = "";
    list.forEach(function (t) {
      var card = el("article", "card"); card.setAttribute("data-id", t.id);
      var body = el("div", "body");
      body.appendChild(el("p", "meta", t.date + " · 時長 " + t.duration + " · #" + t.id));
      var h = el("h2"); var a = el("a", null, t.title);
      a.href = "tracks/" + t.id + ".html"; h.appendChild(a); body.appendChild(h);
      body.appendChild(el("p", "lead", t.description));
      var tags = el("div", "tags");
      t.cats.forEach(function (c) {
        var b = el("button", "tag cat", CAT_NAMES[c]); b.type = "button";
        b.setAttribute("aria-label", "只睇分類 " + CAT_NAMES[c]);
        b.addEventListener("click", function () { state.cat = c; render(); window.scrollTo(0, 0); });
        tags.appendChild(b);
      });
      t.labels.forEach(function (l) {
        var b = el("button", "tag", l); b.type = "button";
        b.setAttribute("aria-label", "用 Label " + l + " 篩選");
        b.addEventListener("click", function () { toggleLabel(l); });
        tags.appendChild(b);
      });
      body.appendChild(tags);
      var row = el("div", "btnrow");
      var play = el("button", "btn primary", "▶ 播放"); play.type = "button";
      play.setAttribute("data-play", t.id);
      play.setAttribute("aria-label", "播放 " + t.title);
      play.addEventListener("click", function () {
        playTrack(t.id, list.map(function (x) { return x.id; }));
      });
      row.appendChild(play);
      var open = el("a", "btn", "課程頁"); open.href = "tracks/" + t.id + ".html";
      row.appendChild(open);
      var copy = el("button", "btn", "複製連結"); copy.type = "button";
      copy.setAttribute("aria-label", "複製連結 " + t.title);
      copy.addEventListener("click", function () {
        copyText(BASE + "tracks/" + t.id + ".html", "已複製課程連結 🌸");
      });
      row.appendChild(copy);
      var dl = el("button", "btn", "下載 MP3"); dl.type = "button";
      dl.setAttribute("aria-label", "下載 MP3 " + t.title);
      dl.addEventListener("click", function () { downloadTrack(t); });
      row.appendChild(dl);
      var share = el("button", "btn", "分享"); share.type = "button";
      share.setAttribute("aria-label", "分享 " + t.title);
      share.addEventListener("click", function () { shareTrack(t); });
      row.appendChild(share);
      body.appendChild(row);
      card.appendChild(body);
      els.grid.appendChild(card);
    });
    updatePlayerUI();
  }
  els.q.addEventListener("input", function () { state.q = els.q.value; render(); });
  els.sort.addEventListener("change", function () { state.sort = els.sort.value; render(); });
  els.clear2.addEventListener("click", function () {
    state = { q: "", cat: "all", labels: [], sort: state.sort };
    els.q.value = ""; render();
  });
  render();
}
"""

TRACK_JS = r"""
(function () {
  var BASE = "https://foodprintcms.github.io/dou-bao-jiang-ke/";
  var id = Number(document.body.getAttribute("data-track-id"));
  var title = document.body.getAttribute("data-title") || "";
  var audio = document.getElementById("audio");
  var toastEl = document.getElementById("toast");
  var timer = null;
  function toast(msg) {
    toastEl.textContent = msg; toastEl.classList.add("show");
    clearTimeout(timer);
    timer = setTimeout(function () { toastEl.classList.remove("show"); }, 2600);
  }
  function copyText(text, okMsg) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(function () { toast(okMsg); },
        function () { toast("複製唔到，連結係：" + text); });
    } else toast("連結係：" + text);
  }
  var url = BASE + "tracks/" + id + ".html";
  document.getElementById("copy").addEventListener("click", function () {
    copyText(url, "已複製課程連結 🌸");
  });
  document.getElementById("share").addEventListener("click", function () {
    if (navigator.share) {
      navigator.share({ title: title, text: title, url: url })
        .catch(function (e) { if (!e || e.name !== "AbortError") copyText(url, "已複製課程連結 🌸"); });
    } else copyText(url, "已複製課程連結 🌸");
  });
  document.getElementById("download").addEventListener("click", function () {
    toast("下載緊 MP3…");
    fetch(audio.src, { referrerPolicy: "no-referrer" })
      .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.blob(); })
      .then(function (blob) {
        var a = document.createElement("a");
        a.href = URL.createObjectURL(blob);
        a.download = title.replace(/[\\/:*?"<>|]/g, " ").slice(0, 80) + ".mp3";
        document.body.appendChild(a); a.click(); a.remove();
        setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
        toast("下載完成 🌸");
      })
      .catch(function () {
        toast("直接下載唔到，幫你開原檔，喺嗰邊另存");
        window.open(audio.src, "_blank", "noopener,noreferrer");
      });
  });
  // Share playback position with the index player (same localStorage).
  var key = "dbjk-pos-" + id, lastSave = 0;
  function save() {
    try {
      if (audio.currentTime > 1 && (!audio.duration || audio.currentTime < audio.duration - 3)) {
        localStorage.setItem(key, String(audio.currentTime));
      } else localStorage.removeItem(key);
      localStorage.setItem("dbjk-last", JSON.stringify({ id: id, pos: audio.currentTime || 0 }));
    } catch (e) { /* private mode */ }
  }
  // Spacious player controls (same as index): status, full title,
  // big seek + time/percent/remaining, labelled buttons, speed chips.
  var fallbackDur = Number(document.body.getAttribute("data-duration-sec")) || 0;
  var playpause = document.getElementById("tplaypause");
  var seek = document.getElementById("tseek");
  var ptime = document.getElementById("tptime");
  var statusEl = document.getElementById("tstatus");
  var errorEl = document.getElementById("terror");
  function fmt(sec) {
    if (!isFinite(sec) || sec < 0) sec = 0;
    var m = Math.floor(sec / 60), s = Math.floor(sec % 60);
    return m + ":" + (s < 10 ? "0" : "") + s;
  }
  function updateUI() {
    var total = audio.duration && isFinite(audio.duration) ? audio.duration : fallbackDur;
    var cur = audio.currentTime || 0;
    if (total > 0) seek.value = String(Math.round(cur / total * 1000));
    var pct = total > 0 ? Math.round(cur / total * 100) : 0;
    ptime.textContent = "本課 " + fmt(cur) + " / 總時長 " + fmt(total) +
      " · " + pct + "% · 剩餘 " + fmt(Math.max(0, total - cur));
    statusEl.textContent = audio.paused ? "已暫停，會記住位置" : "播放中";
    playpause.textContent = audio.paused ? "▶ 播放" : "⏸ 暫停";
    playpause.setAttribute("aria-label", audio.paused ? "播放" : "暫停");
  }
  playpause.addEventListener("click", function () {
    errorEl.hidden = true;
    if (audio.paused) audio.play().catch(function () {
      errorEl.hidden = false;
      errorEl.textContent = "⚠ 呢課暫時播放唔到（音檔載入失敗），試吓下載 MP3 再試。";
    }); else audio.pause();
  });
  document.getElementById("tback15").addEventListener("click", function () {
    audio.currentTime = Math.max(0, audio.currentTime - 15); updateUI();
  });
  document.getElementById("tfwd15").addEventListener("click", function () {
    audio.currentTime = Math.min(audio.duration || 1e9, audio.currentTime + 15); updateUI();
  });
  document.getElementById("trestart").addEventListener("click", function () {
    audio.currentTime = 0; updateUI();
  });
  seek.addEventListener("input", function () {
    if (audio.duration) audio.currentTime = audio.duration * Number(seek.value) / 1000;
    updateUI();
  });
  var speedChips = Array.prototype.slice.call(document.querySelectorAll("[data-speed]"));
  function setSpeed(rate, saveIt) {
    audio.playbackRate = rate || 1;
    speedChips.forEach(function (chip) {
      chip.setAttribute("aria-pressed",
        parseFloat(chip.getAttribute("data-speed")) === audio.playbackRate ? "true" : "false");
    });
    if (saveIt) {
      try { localStorage.setItem("dbjk-speed", String(audio.playbackRate)); } catch (e) {}
    }
  }
  speedChips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      setSpeed(parseFloat(chip.getAttribute("data-speed")) || 1, true);
    });
  });
  try {
    var resume = parseFloat(localStorage.getItem(key) || "0") || 0;
    if (resume > 1) {
      audio.addEventListener("loadedmetadata", function once() {
        audio.removeEventListener("loadedmetadata", once);
        if (audio.duration && resume < audio.duration - 3) {
          audio.currentTime = resume;
          toast("由 " + fmt(resume) + " 續播 🌸");
        }
        updateUI();
      });
    }
    var speed = parseFloat(localStorage.getItem("dbjk-speed") || "1");
    setSpeed(speed || 1, false);
  } catch (e) { setSpeed(1, false); }
  audio.addEventListener("loadedmetadata", function () {
    setSpeed(audio.playbackRate || 1, false); updateUI();
  });
  audio.addEventListener("timeupdate", function () {
    updateUI();
    var now = Date.now();
    if (now - lastSave > 4000) { lastSave = now; save(); }
  });
  audio.addEventListener("play", updateUI);
  audio.addEventListener("pause", function () { save(); updateUI(); });
  audio.addEventListener("ended", function () {
    try { localStorage.removeItem(key); } catch (e) {}
    updateUI();
  });
  audio.addEventListener("error", function () {
    errorEl.hidden = false;
    errorEl.textContent = "⚠ 呢課暫時播放唔到（音檔載入失敗），試吓下載 MP3 再試。";
    toast("呢課暫時播放唔到，試吓下載 MP3");
    updateUI();
  });
  window.addEventListener("pagehide", save);
  updateUI();
})();
"""


def page_head(title, description):
    return (
        "<!DOCTYPE html>\n"
        '<html lang="zh-Hant"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">\n'
        '<meta name="referrer" content="no-referrer">\n'
        f"<title>{esc(title)}</title>"
        f'<meta name="description" content="{esc(description[:120])}">\n'
        f"<style>{CSS}</style></head>"
    )


def index_html(tracks):
    data = [{
        "id": t["id"], "title": t["title"], "description": t["description"],
        "labels": t["labels"], "cats": t["cats"], "date": t["date"],
        "duration": t["duration"], "durationSec": t["durationSec"],
        "audioUrl": t["audioUrl"],
    } for t in tracks]
    cats = [{"slug": s, "name": n} for s, n, _ in CATEGORIES]
    payload = (
        "var TRACKS = " + json.dumps(data, ensure_ascii=False) + ";\n"
        "var CATS = " + json.dumps(cats, ensure_ascii=False) + ";\n"
        "var CAT_NAMES = " + json.dumps(CAT_NAME, ensure_ascii=False) + ";\n"
    ).replace("</", "<\\/")
    total_min = round(sum(t["durationSec"] for t in tracks) / 60)
    return f"""{page_head("豆包講課", f"豆包講課公開鏡像：{len(tracks)} 課 mp3 講課，可搜尋、按分類同 Label 篩選、連播。")}
<body>
<header><div class="wrap">
<p class="kicker">🌸 DOU BAO JIANG KE</p>
<h1>豆包講課</h1>
<p class="lead">mp3 講課收藏，共 {len(tracks)} 課、約 {total_min} 分鐘。可以搜尋、按分類同 Label 篩選、排序，撳播放即聽，底部播放器會跟住篩選清單連播。</p>
</div></header>
<main class="wrap">
<div class="toolbar">
<input id="q" type="search" placeholder="搜尋標題、簡介、Label…" aria-label="搜尋講課">
<select id="sort" aria-label="排序">
<option value="new" selected>最新收錄行先</option><option value="old">最舊收錄行先</option>
<option value="dateNew">課程日期：最新</option><option value="dateOld">課程日期：最舊</option>
<option value="title">標題排序</option><option value="long">時長：長至短</option>
<option value="short">時長：短至長</option>
</select>
</div>
<p class="flabel">分類</p>
<div class="tabs" id="cats" role="group" aria-label="分類篩選"></div>
<p class="flabel">Label（可多選，全部符合先顯示）</p>
<div class="chips" id="labels" role="group" aria-label="Label 篩選"></div>
<p class="count" id="count"></p>
<div class="grid" id="grid"></div>
<div class="empty" id="empty" hidden>冇符合嘅講課，試吓改搜尋字或者清除篩選。<br><button class="btn primary" id="clear2" type="button" style="margin-top:12px">清除全部篩選</button></div>
<footer><p>俾 agent 讀嘅 Markdown 索引：<a href="{BASE}index.md">{BASE}index.md</a>（先揀分類或者 Label，再入每課；全部完整 URL）</p></footer>
</main>
<div id="playerbar" hidden><div class="inner">
<div id="nowstatus"></div>
<div id="nowtitle"></div>
<div id="nowmeta"></div>
<div id="nowerror" hidden></div>
<div class="seekrow">
<input id="seek" type="range" min="0" max="1000" value="0" aria-label="播放進度">
<div id="ptime">本課 0:00 / 總時長 0:00 · 0% · 剩餘 0:00</div>
</div>
<div id="nextline"></div>
<div class="prow">
<button class="pbtn" id="prev" type="button" aria-label="上一課">⏮ 上一課</button>
<button class="pbtn" id="back15" type="button" aria-label="後退 15 秒">−15秒</button>
<button class="pbtn main" id="playpause" type="button" aria-label="播放">▶ 播放</button>
<button class="pbtn" id="fwd15" type="button" aria-label="快進 15 秒">+15秒</button>
<button class="pbtn" id="next" type="button" aria-label="下一課">下一課 ⏭</button>
<button class="pbtn" id="restart" type="button" aria-label="由頭聽">↺ 由頭聽</button>
</div>
<div class="speedrow" role="group" aria-label="播放速度">
<span class="slabel">速度</span>
<button class="speedchip" type="button" data-speed="0.75" aria-pressed="false">0.75×</button>
<button class="speedchip" type="button" data-speed="1" aria-pressed="true">1×</button>
<button class="speedchip" type="button" data-speed="1.25" aria-pressed="false">1.25×</button>
<button class="speedchip" type="button" data-speed="1.5" aria-pressed="false">1.5×</button>
<button class="speedchip" type="button" data-speed="2" aria-pressed="false">2×</button>
</div>
</div></div>
<audio id="audio" preload="none" referrerpolicy="no-referrer"></audio>
<div id="toast" role="status"></div>
<script>
{payload}{INDEX_JS}{INDEX_DOM_JS}</script>
</body></html>
"""


def track_html(t):
    cat_tags = "".join(
        f'<a class="tag cat" href="../index.html?cat={c}">{esc(CAT_NAME[c])}</a>'
        for c in t["cats"])
    label_tags = "".join(
        f'<a class="tag" href="../index.html?label={esc(_quote(l))}">{esc(l)}</a>'
        for l in t["labels"])
    cb_sep = "&" if "?" in t["audioUrl"] else "?"
    audio_src = esc(t["audioUrl"] + cb_sep + "cb=1")
    cat_names = "、".join(CAT_NAME[c] for c in t["cats"])
    return f"""{page_head(t["title"] + " | 豆包講課", t["description"])}
<body data-track-id="{t["id"]}" data-title="{esc(t["title"])}" data-duration-sec="{t["durationSec"]}">
<main class="wrap"><article class="lecture">
<p><a href="../index.html">← 豆包講課</a> · <a href="{t["id"]}.md">Markdown 版本</a></p>
<h1>{esc(t["title"])}</h1>
<p class="meta">{t["date"]} · 時長 {t["duration"]} · #{t["id"]}</p>
<div class="tags" style="margin-top:8px">{cat_tags}{label_tags}</div>
<div class="playerbox">
<div id="tstatus">已暫停，會記住位置</div>
<div id="ttitle">{esc(t["title"])}</div>
<div id="tmeta">{t["date"]} · {esc(cat_names)} · {esc("、".join(t["labels"]))}</div>
<div id="terror" hidden></div>
<input id="tseek" type="range" min="0" max="1000" value="0" aria-label="播放進度">
<div id="tptime">本課 0:00 / 總時長 {t["duration"]} · 0% · 剩餘 {t["duration"]}</div>
<div class="prow">
<button class="pbtn" id="tback15" type="button" aria-label="後退 15 秒">−15秒</button>
<button class="pbtn main" id="tplaypause" type="button" aria-label="播放">▶ 播放</button>
<button class="pbtn" id="tfwd15" type="button" aria-label="快進 15 秒">+15秒</button>
<button class="pbtn" id="trestart" type="button" aria-label="由頭聽">↺ 由頭聽</button>
</div>
<div class="speedrow" role="group" aria-label="播放速度">
<span class="slabel">速度</span>
<button class="speedchip" type="button" data-speed="0.75" aria-pressed="false">0.75×</button>
<button class="speedchip" type="button" data-speed="1" aria-pressed="true">1×</button>
<button class="speedchip" type="button" data-speed="1.25" aria-pressed="false">1.25×</button>
<button class="speedchip" type="button" data-speed="1.5" aria-pressed="false">1.5×</button>
<button class="speedchip" type="button" data-speed="2" aria-pressed="false">2×</button>
</div>
</div>
<audio id="audio" preload="metadata" referrerpolicy="no-referrer" src="{audio_src}"></audio>
<div class="toolbar2">
<button class="btn" id="copy" type="button">複製連結</button>
<button class="btn" id="download" type="button">下載 MP3</button>
<button class="btn" id="share" type="button">分享</button>
<a class="btn" href="../index.html">返清單</a>
</div>
<p>{esc(t["description"])}</p>
<footer><p>Markdown 索引：<a href="{BASE}index.md">{BASE}index.md</a></p></footer>
</article></main>
<div id="toast" role="status"></div>
<script>{TRACK_JS}</script>
</body></html>
"""


def _quote(s):
    from urllib.parse import quote
    return quote(s, safe="")


def write_indexes(tracks, label_counter, label_slugs):
    cat_tracks = {slug: [t for t in tracks if slug in t["cats"]]
                  for slug, _, _ in CATEGORIES}
    label_tracks = {l: [t for t in tracks if l in t["labels"]]
                    for l in label_counter}
    ordered_labels = sorted(label_counter.items(),
                            key=lambda kv: (-kv[1], kv[0].lower(), kv[0]))

    # categories/<slug>.md + labels/<slug>.md (agent picks a slice first)
    for folder in ("categories", "labels"):
        d = ROOT / folder
        if d.exists():
            shutil.rmtree(d)
        d.mkdir()
    for slug, name, blurb in CATEGORIES:
        items = cat_tracks[slug]
        body = (f"# 豆包講課分類：{name}\n\n{blurb}\n\n"
                f"呢個分類有 {len(items)} 課。主索引：{BASE}index.md\n\n"
                + "\n".join(lecture_md_block(t) for t in items))
        (ROOT / "categories" / f"{slug}.md").write_text(body, encoding="utf-8")
    for label, _count in ordered_labels:
        items = label_tracks[label]
        body = (f"# 豆包講課 Label：{label}\n\n"
                f"呢個 Label 有 {len(items)} 課。主索引：{BASE}index.md\n\n"
                + "\n".join(lecture_md_block(t) for t in items))
        (ROOT / "labels" / f"{label_slugs[label]}.md").write_text(body, encoding="utf-8")

    # index.md — categories first, then labels, then every lecture.
    lines = [
        "# 豆包講課\n",
        f"mp3 講課收藏，共 {len(tracks)} 課。俾 agent 用：先揀分類或者 Label，再入每課。"
        "所有連結都係完整 URL。\n",
        f"網站主頁（可搜尋、篩選、連播）：{BASE}\n",
        "## 分類索引（先揀分類）\n",
    ]
    for slug, name, _blurb in CATEGORIES:
        lines.append(f"- {name}（{len(cat_tracks[slug])} 課）: {BASE}categories/{slug}.md")
    lines.append("\n## Label 索引\n")
    for label, count in ordered_labels:
        lines.append(f"- {label}（{count} 課）: {BASE}labels/{label_slugs[label]}.md")
    lines.append("\n## 全部講課（最新收錄行先）\n")
    lines.append("\n".join(lecture_md_block(t) for t in tracks))
    (ROOT / "index.md").write_text("\n".join(lines), encoding="utf-8")

    # llms.txt — every public URL, full URLs only, zero relative links.
    out = [
        "# 豆包講課",
        "",
        "Agent-readable public mirror of an mp3 lecture collection. "
        "Pick a category or label index first, then fetch lectures in "
        "HTML or Markdown with direct mp3 links. All URLs are absolute.",
        "",
        f"- 主頁（搜尋／篩選／連播）: {BASE}",
        f"- Markdown 主索引: {BASE}index.md",
        "",
        "## 分類索引",
        "",
    ]
    for slug, name, _blurb in CATEGORIES:
        out.append(f"- {name}（{len(cat_tracks[slug])} 課）: {BASE}categories/{slug}.md")
    out += ["", "## Label 索引", ""]
    for label, count in ordered_labels:
        out.append(f"- {label}（{count} 課）: {BASE}labels/{label_slugs[label]}.md")
    out += ["", "## 全部講課（最新收錄行先）", ""]
    for t in tracks:
        out.append(f"- {t['title']} ({t['date']}, {t['duration']})")
        out.append(f"  - {BASE}tracks/{t['id']}.html")
        out.append(f"  - {BASE}tracks/{t['id']}.md")
        out.append(f"  - {t['audioUrl']}")
    (ROOT / "llms.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
    return cat_tracks


def main():
    tracks = load_tracks()
    label_counter = Counter(l for t in tracks for l in t["labels"])
    label_slugs = assign_label_slugs(label_counter)

    (ROOT / "index.html").write_text(index_html(tracks), encoding="utf-8")
    for t in tracks:
        (ROOT / "tracks" / f"{t['id']}.html").write_text(track_html(t), encoding="utf-8")
        (ROOT / "tracks" / f"{t['id']}.md").write_text(track_md(t), encoding="utf-8")
    cat_tracks = write_indexes(tracks, label_counter, label_slugs)

    print(f"tracks: {len(tracks)}")
    for slug, name, _ in CATEGORIES:
        print(f"  category {slug} ({name}): {len(cat_tracks[slug])}")
    print(f"labels: {len(label_counter)}")
    print("wrote index.html, index.md, llms.txt, categories/, labels/, tracks/*.html|md")


if __name__ == "__main__":
    main()
