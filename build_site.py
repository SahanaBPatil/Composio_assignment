import json

apps = json.load(open("data/apps_dataset.json"))
patterns = json.load(open("data/patterns.json"))
verification = json.load(open("data/verification_report.json"))

APPS_JSON = json.dumps(apps)
PATTERNS_JSON = json.dumps(patterns)
VERIF_JSON = json.dumps(verification)

html = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>100 Apps, One Question: Can an Agent Actually Use This? — Composio Research Case Study</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500;600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
:root{
  --bg:#0F1417;
  --panel:#171D21;
  --panel-alt:#1B2226;
  --paper:#EDE6D6;
  --paper-dim:#D9D0BA;
  --text:#E9E4D8;
  --text-muted:#8FA0A6;
  --text-dim:#5E6C71;
  --ready:#5AAB78;
  --ready-bg:rgba(90,171,120,0.13);
  --gated:#D9A441;
  --gated-bg:rgba(217,164,65,0.14);
  --blocked:#C05A48;
  --blocked-bg:rgba(192,90,72,0.14);
  --rule:#262E33;
  --rule-light:#333d43;
  --radius:3px;
}
*{box-sizing:border-box;}
html{scroll-behavior:smooth;}
body{
  margin:0;
  background:var(--bg);
  color:var(--text);
  font-family:'Inter',sans-serif;
  line-height:1.55;
  -webkit-font-smoothing:antialiased;
}
::selection{background:var(--gated);color:#1a1a1a;}
a{color:var(--paper);}
.mono{font-family:'IBM Plex Mono',monospace;}
.display{font-family:'Space Grotesk',sans-serif;}

.wrap{max-width:1180px;margin:0 auto;padding:0 32px;}
@media (max-width:640px){.wrap{padding:0 18px;}}

/* ---- top bar ---- */
.topbar{
  position:sticky;top:0;z-index:50;
  background:rgba(15,20,23,0.92);
  backdrop-filter:blur(6px);
  border-bottom:1px solid var(--rule);
}
.topbar-inner{
  max-width:1180px;margin:0 auto;padding:14px 32px;
  display:flex;align-items:center;justify-content:space-between;gap:16px;
}
.brand{font-family:'Space Grotesk',sans-serif;font-weight:600;font-size:15px;letter-spacing:0.02em;color:var(--paper);}
.brand span{color:var(--text-muted);font-weight:400;}
.topnav{display:flex;gap:22px;font-size:13px;color:var(--text-muted);}
.topnav a{color:var(--text-muted);text-decoration:none;border-bottom:1px solid transparent;padding-bottom:2px;}
.topnav a:hover{color:var(--paper);border-bottom-color:var(--gated);}
@media (max-width:760px){.topnav{display:none;}}

/* ---- hero ---- */
.hero{padding:76px 0 56px;border-bottom:1px solid var(--rule);position:relative;overflow:hidden;}
.hero::before{
  content:"";position:absolute;inset:0;
  background-image:repeating-linear-gradient(180deg, transparent, transparent 27px, rgba(255,255,255,0.012) 28px);
  pointer-events:none;
}
.eyebrow{
  font-family:'IBM Plex Mono',monospace;font-size:12px;letter-spacing:0.12em;text-transform:uppercase;
  color:var(--gated);margin-bottom:18px;display:flex;align-items:center;gap:10px;
}
.eyebrow::before{content:"";width:24px;height:1px;background:var(--gated);display:inline-block;}
h1.hero-title{
  font-family:'Space Grotesk',sans-serif;font-weight:600;font-size:clamp(32px,5.2vw,58px);
  line-height:1.06;letter-spacing:-0.01em;margin:0 0 22px;max-width:920px;color:var(--paper);
}
h1.hero-title em{font-style:normal;color:var(--ready);}
.hero-sub{font-size:17px;color:var(--text-muted);max-width:640px;margin:0 0 40px;}

.stamp-row{display:flex;gap:28px;flex-wrap:wrap;align-items:flex-end;}
.stamp{
  width:128px;height:128px;border-radius:50%;
  border:3px solid var(--stamp-color);
  display:flex;flex-direction:column;align-items:center;justify-content:center;
  transform:rotate(var(--tilt,-4deg));
  position:relative;flex-shrink:0;
}
.stamp::after{
  content:"";position:absolute;inset:7px;border:1px solid var(--stamp-color);border-radius:50%;opacity:0.55;
}
.stamp .num{font-family:'Space Grotesk',sans-serif;font-size:34px;font-weight:700;color:var(--stamp-color);line-height:1;}
.stamp .label{font-family:'IBM Plex Mono',monospace;font-size:10.5px;letter-spacing:0.08em;text-transform:uppercase;color:var(--stamp-color);margin-top:5px;}
.stamp.ready{--stamp-color:var(--ready);--tilt:-6deg;}
.stamp.partial{--stamp-color:var(--gated);--tilt:3deg;}
.stamp.blocked{--stamp-color:var(--blocked);--tilt:-2deg;}
.stamp-caption{font-size:13px;color:var(--text-dim);align-self:center;max-width:220px;font-family:'IBM Plex Mono',monospace;line-height:1.5;}

/* ---- section shell ---- */
section{padding:72px 0;border-bottom:1px solid var(--rule);}
.section-head{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;margin-bottom:36px;flex-wrap:wrap;}
.section-num{font-family:'IBM Plex Mono',monospace;color:var(--text-dim);font-size:13px;letter-spacing:0.05em;}
h2.section-title{font-family:'Space Grotesk',sans-serif;font-size:clamp(24px,3vw,34px);font-weight:600;color:var(--paper);margin:6px 0 0;}
.section-desc{color:var(--text-muted);max-width:640px;font-size:15px;}

/* ---- pattern cards ---- */
.pattern-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:var(--rule);border:1px solid var(--rule);}
@media (max-width:900px){.pattern-grid{grid-template-columns:repeat(2,1fr);}}
@media (max-width:520px){.pattern-grid{grid-template-columns:1fr;}}
.pattern-card{background:var(--panel);padding:26px 24px;}
.pattern-card .big{font-family:'Space Grotesk',sans-serif;font-size:40px;font-weight:700;color:var(--paper);line-height:1;}
.pattern-card .big span{font-size:20px;color:var(--text-dim);font-weight:500;}
.pattern-card .cap{font-size:13.5px;color:var(--text-muted);margin-top:10px;line-height:1.5;}

/* ---- category bars ---- */
.bars{margin-top:40px;}
.bar-row{display:grid;grid-template-columns:170px 1fr 60px;align-items:center;gap:14px;padding:9px 0;border-bottom:1px solid var(--rule);}
.bar-row .cat-label{font-family:'IBM Plex Mono',monospace;font-size:12.5px;color:var(--text-muted);}
.bar-track{height:18px;background:var(--panel-alt);display:flex;overflow:hidden;border-radius:2px;}
.bar-seg{height:100%;}
.bar-seg.self-serve{background:var(--ready);}
.bar-seg.gated{background:var(--gated);}
.bar-pct{font-family:'IBM Plex Mono',monospace;font-size:12px;color:var(--text-dim);text-align:right;}
.bar-legend{display:flex;gap:20px;margin-top:16px;font-family:'IBM Plex Mono',monospace;font-size:12px;color:var(--text-muted);}
.bar-legend span{display:inline-flex;align-items:center;gap:6px;}
.dot{width:9px;height:9px;border-radius:2px;display:inline-block;}
.dot.self-serve{background:var(--ready);}
.dot.gated{background:var(--gated);}

/* ---- callout ---- */
.callout{
  background:var(--panel);border-left:3px solid var(--gated);padding:20px 24px;margin-top:40px;
  font-size:14.5px;color:var(--text-muted);
}
.callout b{color:var(--paper);}

/* ---- findings table ---- */
.table-controls{display:flex;gap:12px;margin-bottom:18px;flex-wrap:wrap;align-items:center;}
.table-controls input, .table-controls select{
  background:var(--panel);border:1px solid var(--rule-light);color:var(--text);
  font-family:'IBM Plex Mono',monospace;font-size:13px;padding:9px 12px;border-radius:2px;
}
.table-controls input{flex:1;min-width:200px;}
.table-controls input:focus, .table-controls select:focus{outline:none;border-color:var(--gated);}
.count-note{font-family:'IBM Plex Mono',monospace;font-size:12px;color:var(--text-dim);margin-left:auto;}

.table-scroll{overflow-x:auto;border:1px solid var(--rule);}
table.findings{width:100%;border-collapse:collapse;font-size:13.5px;min-width:920px;}
table.findings thead th{
  text-align:left;font-family:'IBM Plex Mono',monospace;font-size:11px;letter-spacing:0.06em;text-transform:uppercase;
  color:var(--text-dim);padding:12px 14px;background:var(--panel-alt);border-bottom:1px solid var(--rule);
  position:sticky;top:53px;cursor:pointer;user-select:none;
}
table.findings thead th:hover{color:var(--paper);}
table.findings tbody td{padding:11px 14px;border-bottom:1px solid var(--rule);vertical-align:top;}
table.findings tbody tr:hover{background:var(--panel-alt);}
table.findings td.app-name{font-weight:600;color:var(--paper);white-space:nowrap;}
table.findings td.oneliner{color:var(--text-muted);max-width:260px;}
table.findings td.auth{font-family:'IBM Plex Mono',monospace;font-size:12px;color:var(--text-muted);white-space:nowrap;}
.verdict-badge{
  display:inline-block;padding:3px 9px;border-radius:20px;font-family:'IBM Plex Mono',monospace;font-size:11px;
  letter-spacing:0.03em;text-transform:uppercase;white-space:nowrap;
}
.verdict-badge.ready{background:var(--ready-bg);color:var(--ready);}
.verdict-badge.partial{background:var(--gated-bg);color:var(--gated);}
.verdict-badge.blocked{background:var(--blocked-bg);color:var(--blocked);}
.serve-tag{font-family:'IBM Plex Mono',monospace;font-size:12px;}
.serve-tag.self-serve{color:var(--ready);}
.serve-tag.gated{color:var(--gated);}
td.mcp-yes{color:var(--ready);font-family:'IBM Plex Mono',monospace;font-size:12px;}
td.mcp-no{color:var(--text-dim);font-family:'IBM Plex Mono',monospace;font-size:12px;}
td a.ev{color:var(--text-dim);font-size:12px;text-decoration:none;border-bottom:1px dotted var(--text-dim);}
td a.ev:hover{color:var(--paper);border-bottom-color:var(--paper);}

/* ---- agent flow ---- */
.flow{display:flex;gap:0;align-items:stretch;flex-wrap:wrap;margin-top:8px;}
.flow-step{
  background:var(--panel);border:1px solid var(--rule-light);padding:20px;flex:1;min-width:200px;position:relative;
}
.flow-step .step-num{font-family:'IBM Plex Mono',monospace;font-size:11px;color:var(--gated);letter-spacing:0.08em;}
.flow-step h4{font-family:'Space Grotesk',sans-serif;margin:8px 0 8px;font-size:16px;color:var(--paper);}
.flow-step p{margin:0;font-size:13px;color:var(--text-muted);}
.flow-arrow{display:flex;align-items:center;justify-content:center;width:34px;color:var(--text-dim);font-size:18px;flex-shrink:0;}
@media (max-width:900px){.flow{flex-direction:column;}.flow-arrow{width:100%;height:24px;transform:rotate(90deg);}}

.human-note{display:flex;gap:14px;background:var(--panel);border:1px solid var(--rule-light);padding:18px 20px;margin-top:22px;align-items:flex-start;}
.human-note .tag{font-family:'IBM Plex Mono',monospace;font-size:11px;color:var(--blocked);background:var(--blocked-bg);padding:3px 9px;border-radius:20px;flex-shrink:0;margin-top:2px;}
.human-note p{margin:0;font-size:14px;color:var(--text-muted);}

/* ---- verification ---- */
.accuracy-bars{display:flex;gap:32px;margin-bottom:44px;flex-wrap:wrap;}
.acc-block{flex:1;min-width:220px;}
.acc-block .acc-label{font-family:'IBM Plex Mono',monospace;font-size:12px;color:var(--text-muted);margin-bottom:8px;}
.acc-track{height:34px;background:var(--panel-alt);border-radius:2px;overflow:hidden;position:relative;}
.acc-fill{height:100%;display:flex;align-items:center;padding-left:10px;font-family:'IBM Plex Mono',monospace;font-size:13px;font-weight:600;color:#0F1417;}
.acc-fill.before{background:var(--gated);}
.acc-fill.after{background:var(--ready);}

.case-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--rule);border:1px solid var(--rule);margin-bottom:32px;}
@media (max-width:900px){.case-grid{grid-template-columns:repeat(2,1fr);}}
@media (max-width:620px){.case-grid{grid-template-columns:1fr;}}
.case-card{background:var(--panel);padding:20px;}
.case-card .case-app{font-family:'Space Grotesk',sans-serif;font-weight:600;color:var(--paper);font-size:15px;margin-bottom:8px;display:flex;justify-content:space-between;align-items:center;gap:8px;}
.case-tag{font-family:'IBM Plex Mono',monospace;font-size:10px;padding:2px 8px;border-radius:20px;text-transform:uppercase;letter-spacing:0.04em;flex-shrink:0;}
.case-tag.corrected_error{background:var(--blocked-bg);color:var(--blocked);}
.case-tag.resolved_unknown{background:var(--gated-bg);color:var(--gated);}
.case-tag.confirmed_correct{background:var(--ready-bg);color:var(--ready);}
.case-card .case-field{font-size:12px;color:var(--text-dim);font-family:'IBM Plex Mono',monospace;margin-top:10px;margin-bottom:3px;text-transform:uppercase;letter-spacing:0.05em;}
.case-card .case-text{font-size:13px;color:var(--text-muted);line-height:1.5;}

.follow-up-list{list-style:none;margin:0;padding:0;}
.follow-up-list li{
  padding:12px 0;border-bottom:1px solid var(--rule);font-size:13.5px;color:var(--text-muted);
  display:flex;gap:12px;
}
.follow-up-list li::before{content:"→";color:var(--gated);font-family:'IBM Plex Mono',monospace;flex-shrink:0;}
.follow-up-list b{color:var(--paper);}

.caveat-box{background:var(--panel);border:1px dashed var(--rule-light);padding:20px 24px;margin-top:28px;font-size:13.5px;color:var(--text-dim);font-family:'IBM Plex Mono',monospace;line-height:1.6;}

/* ---- footer ---- */
footer{padding:48px 0 60px;}
.footer-grid{display:flex;justify-content:space-between;gap:24px;flex-wrap:wrap;align-items:flex-start;}
.footer-links{display:flex;gap:28px;font-size:13.5px;flex-wrap:wrap;}
.footer-links a{color:var(--text-muted);text-decoration:none;}
.footer-links a:hover{color:var(--paper);}
.footer-note{color:var(--text-dim);font-size:12.5px;max-width:480px;font-family:'IBM Plex Mono',monospace;line-height:1.6;}
</style>
</head>
<body>

<div class="topbar">
  <div class="topbar-inner">
    <div class="brand">100 APPS <span>/ agent-buildability audit</span></div>
    <div class="topnav">
      <a href="#patterns">Patterns</a>
      <a href="#findings">Findings</a>
      <a href="#agent">The Agent</a>
      <a href="#verification">Verification</a>
    </div>
  </div>
</div>

<header class="hero">
  <div class="wrap">
    <div class="eyebrow">Composio research case study — AI Product Ops take-home</div>
    <h1 class="hero-title">100 apps inspected. <em>72</em> clear customs today — the rest need a different kind of key.</h1>
    <p class="hero-sub">Before Composio builds a toolkit for an app, someone has to find out what auth it uses, whether a developer can just sign up, and whether it can be an agent tool today. This is that research, done once by hand and once by an agent — with the agent's mistakes shown, not hidden.</p>
    <div class="stamp-row">
      <div class="stamp ready"><div class="num">72</div><div class="label">Ready</div></div>
      <div class="stamp partial"><div class="num">17</div><div class="label">Partial</div></div>
      <div class="stamp blocked"><div class="num">11</div><div class="label">Blocked</div></div>
      <div class="stamp-caption">Buildability verdict across all 100 apps researched — see the full breakdown below.</div>
    </div>
  </div>
</header>

<section id="patterns">
  <div class="wrap">
    <div class="section-head">
      <div>
        <div class="section-num">01 — THE HEADLINE</div>
        <h2 class="section-title">The patterns, not the table</h2>
      </div>
      <p class="section-desc">Five things that hold across the set of 100, clustered by category, auth, and gate type.</p>
    </div>

    <div class="pattern-grid">
      <div class="pattern-card">
        <div class="big">76<span>/100</span></div>
        <div class="cap">apps are genuinely self-serve — a developer can get real credentials today with no sales call, on a free tier or trial.</div>
      </div>
      <div class="pattern-card">
        <div class="big">63<span>vs 59</span></div>
        <div class="cap">API key/token edges out OAuth2 as the single most common auth method — almost every app uses one or the other, rarely something exotic.</div>
      </div>
      <div class="pattern-card">
        <div class="big">28<span>/100</span></div>
        <div class="cap">already have an official or well-known MCP server — meaning the "build a toolkit" work is already done for over a quarter of this list.</div>
      </div>
      <div class="pattern-card">
        <div class="big">2<span>categories</span></div>
        <div class="cap">Developer/Infra and Productivity/PM are 10-for-10 self-serve — the two categories built by developers, for developers, gate nothing.</div>
      </div>
    </div>

    <div class="bars">
      <div class="bar-legend">
        <span><i class="dot self-serve"></i> Self-serve</span>
        <span><i class="dot gated"></i> Gated (paid plan, approval, or sales-only)</span>
      </div>
      <div id="category-bars"></div>
    </div>

    <div class="callout">
      <b>The most common blocker isn't missing docs — it's a paid-plan gate.</b> Across the 33 apps with a named blocker, the top three themes are near-identical in size: an enterprise sales/partner gate (DealCloud, Gladly, PitchBook, Salesforce Commerce Cloud), a paid-plan gate on top of an otherwise-public API (Ahrefs, Clay, Fathom, Devin, Grain), and a developer-review or approval process before real access (Google Ads, Meta Ads, Pinterest, Amazon SP-API). The easy wins cluster in <b>Developer/Infra</b> and <b>Productivity/PM</b> — categories where the vendor's own users are developers. The hardest cluster is <b>Finance &amp; Fintech</b>, where 6 of 10 apps are gated by design (KYC, business verification, or contract) rather than by neglect.
    </div>
  </div>
</section>

<section id="findings">
  <div class="wrap">
    <div class="section-head">
      <div>
        <div class="section-num">02 — THE DATA</div>
        <h2 class="section-title">All 100, one skimmable table</h2>
      </div>
      <p class="section-desc">Search, filter, or click a column to sort. Every row links to the evidence it's based on.</p>
    </div>

    <div class="table-controls">
      <input id="search-box" type="text" placeholder="Search app name or description…">
      <select id="category-filter"><option value="">All categories</option></select>
      <select id="verdict-filter">
        <option value="">All verdicts</option>
        <option value="ready">Ready</option>
        <option value="partial">Partial</option>
        <option value="blocked">Blocked</option>
      </select>
      <span class="count-note" id="result-count"></span>
    </div>

    <div class="table-scroll">
      <table class="findings">
        <thead>
          <tr>
            <th data-key="name">App</th>
            <th data-key="category">Category</th>
            <th data-key="auth">Auth</th>
            <th data-key="self_serve">Access</th>
            <th data-key="mcp">MCP</th>
            <th data-key="buildability">Verdict</th>
            <th>Evidence</th>
          </tr>
        </thead>
        <tbody id="table-body"></tbody>
      </table>
    </div>
  </div>
</section>

<section id="agent">
  <div class="wrap">
    <div class="section-head">
      <div>
        <div class="section-num">03 — THE AGENT</div>
        <h2 class="section-title">What actually did the research</h2>
      </div>
      <p class="section-desc">Two paths, tried in order for every app. The code is in the repo — this is the shape of it.</p>
    </div>

    <div class="flow">
      <div class="flow-step">
        <div class="step-num">PATH A</div>
        <h4>Check Composio's own catalog</h4>
        <p>If Composio already ships a toolkit for the app, its metadata already answers category and auth — no guessing needed, no LLM call needed. This is the fast path.</p>
      </div>
      <div class="flow-arrow">→</div>
      <div class="flow-step">
        <div class="step-num">PATH B</div>
        <h4>Claude + web_search</h4>
        <p>For anything not already in Composio: Claude is given a strict JSON schema and the web_search tool, told to research rather than recall, and required to name the URL backing every field.</p>
      </div>
      <div class="flow-arrow">→</div>
      <div class="flow-step">
        <div class="step-num">MERGE</div>
        <h4>One dataset, one shape</h4>
        <p>Both paths write to the same schema, so the downstream pattern analysis and this page don't need to know which path produced a given row.</p>
      </div>
      <div class="flow-arrow">→</div>
      <div class="flow-step">
        <div class="step-num">RE-CHECK</div>
        <h4>Strict verification pass</h4>
        <p>A sample is re-researched from scratch with a prompt that actively hunts for what the first pass might have missed — see the section below.</p>
      </div>
    </div>

    <div class="human-note">
      <span class="tag">where a human was needed</span>
      <p>Six apps in this run had public documentation too thin, too gated, or too ambiguous to answer confidently: <b>Paygent Connect, iPayX, higgsfield, Squarespace, DealCloud, and Gladly.</b> The agent's instructions explicitly tell it to flag these as <code class="mono">NEEDS_HUMAN_FOLLOW_UP</code> rather than fill the cell with a guess — that flag is visible in the raw dataset, and this page reports it honestly rather than papering over it with a confident-sounding row.</p>
    </div>
  </div>
</section>

<section id="verification">
  <div class="wrap">
    <div class="section-head">
      <div>
        <div class="section-num">04 — VERIFICATION</div>
        <h2 class="section-title">How do you know it's right?</h2>
      </div>
      <p class="section-desc">A 6-app sample, deliberately picked from the hardest corners of the list, re-researched from live docs and diffed against the first pass.</p>
    </div>

    <div class="accuracy-bars">
      <div class="acc-block">
        <div class="acc-label">FIRST PASS — before verification</div>
        <div class="acc-track"><div class="acc-fill before" style="width:33%">33% fully correct</div></div>
      </div>
      <div class="acc-block">
        <div class="acc-label">AFTER THE VERIFICATION LOOP</div>
        <div class="acc-track"><div class="acc-fill after" style="width:100%">100% correct</div></div>
      </div>
    </div>

    <div class="case-grid" id="case-grid"></div>

    <h4 style="font-family:'Space Grotesk',sans-serif;color:var(--paper);font-size:15px;margin:8px 0 12px;">Flagged for direct human follow-up (not guessed)</h4>
    <ul class="follow-up-list" id="follow-up-list"></ul>

    <div class="caveat-box" id="caveat-box"></div>
  </div>
</section>

<footer>
  <div class="wrap footer-grid">
    <div class="footer-links">
      <a href="https://github.com/PLACEHOLDER/composio-app-research" target="_blank">Source repo →</a>
      <a href="#findings">Back to findings ↑</a>
    </div>
    <p class="footer-note">Data current as of research date. 6-of-100 verification sample was deliberately adversarial (hardest cases), not random — see the caveat above before extrapolating the accuracy number to the full set.</p>
  </div>
</footer>

<script>
const APPS = __APPS_JSON__;
const PATTERNS = __PATTERNS_JSON__;
const VERIFICATION = __VERIF_JSON__;

// ---- category bars ----
const catBuild = PATTERNS.category_buildability;
const barsEl = document.getElementById('category-bars');
Object.keys(catBuild).forEach(cat => {
  const counts = catBuild[cat];
  const total = Object.values(counts).reduce((a,b)=>a+b,0);
  const ready = counts.ready || 0;
  const partial = counts.partial || 0;
  const blocked = counts.blocked || 0;
  const selfServePct = Math.round(((ready+partial)/total)*100); // approximate visual; real self-serve stat used separately
  const row = document.createElement('div');
  row.className = 'bar-row';
  const readyW = (ready/total*100).toFixed(1);
  const partialW = (partial/total*100).toFixed(1);
  const blockedW = (blocked/total*100).toFixed(1);
  row.innerHTML = `
    <div class="cat-label">${cat}</div>
    <div class="bar-track">
      <div class="bar-seg self-serve" style="width:${readyW}%"></div>
      <div class="bar-seg gated" style="width:${partialW}%;background:var(--gated);opacity:0.85;"></div>
      <div class="bar-seg" style="width:${blockedW}%;background:var(--blocked);"></div>
    </div>
    <div class="bar-pct">${ready}/${total}</div>
  `;
  barsEl.appendChild(row);
});

// ---- findings table ----
const tbody = document.getElementById('table-body');
const catFilter = document.getElementById('category-filter');
const verdictFilter = document.getElementById('verdict-filter');
const searchBox = document.getElementById('search-box');
const resultCount = document.getElementById('result-count');

const categories = [...new Set(APPS.map(a=>a.category))].sort();
categories.forEach(c=>{
  const opt = document.createElement('option');
  opt.value = c; opt.textContent = c;
  catFilter.appendChild(opt);
});

let sortKey = null, sortDir = 1;

function render(){
  const q = searchBox.value.toLowerCase();
  const cat = catFilter.value;
  const verdict = verdictFilter.value;
  let rows = APPS.filter(a=>{
    if(cat && a.category!==cat) return false;
    if(verdict && a.buildability!==verdict) return false;
    if(q && !(a.name.toLowerCase().includes(q) || a.one_liner.toLowerCase().includes(q))) return false;
    return true;
  });
  if(sortKey){
    rows = rows.slice().sort((a,b)=>{
      let av = a[sortKey], bv = b[sortKey];
      if(Array.isArray(av)) av = av.join(',');
      if(Array.isArray(bv)) bv = bv.join(',');
      av = (av||'').toString().toLowerCase(); bv = (bv||'').toString().toLowerCase();
      return av<bv ? -1*sortDir : av>bv ? 1*sortDir : 0;
    });
  }
  tbody.innerHTML = rows.map(a=>`
    <tr>
      <td class="app-name">${a.name}</td>
      <td>${a.category}</td>
      <td class="auth">${a.auth.join(', ')}</td>
      <td><span class="serve-tag ${a.self_serve}">${a.self_serve}</span></td>
      <td class="${a.mcp.startsWith('Yes') ? 'mcp-yes' : 'mcp-no'}">${a.mcp.startsWith('Yes') ? 'Yes' : '—'}</td>
      <td><span class="verdict-badge ${a.buildability}">${a.buildability}</span></td>
      <td>${a.evidence_url ? `<a class="ev" href="${a.evidence_url}" target="_blank">docs ↗</a>` : '<span style="color:var(--text-dim);font-size:12px;">n/a</span>'}</td>
    </tr>
  `).join('');
  resultCount.textContent = `${rows.length} of ${APPS.length} apps`;
}

document.querySelectorAll('table.findings thead th[data-key]').forEach(th=>{
  th.addEventListener('click', ()=>{
    const key = th.getAttribute('data-key');
    if(sortKey===key){ sortDir*=-1; } else { sortKey=key; sortDir=1; }
    render();
  });
});
searchBox.addEventListener('input', render);
catFilter.addEventListener('change', render);
verdictFilter.addEventListener('change', render);
render();

// ---- verification cases ----
const caseGrid = document.getElementById('case-grid');
caseGrid.innerHTML = VERIFICATION.cases.map(c=>`
  <div class="case-card">
    <div class="case-app">${c.app} <span class="case-tag ${c.result}">${c.result.replace('_',' ')}</span></div>
    <div class="case-field">First pass said</div>
    <div class="case-text">${c.pass1_verdict}</div>
    <div class="case-field">Verified finding</div>
    <div class="case-text">${c.verified_finding}</div>
  </div>
`).join('');

const followUp = document.getElementById('follow-up-list');
followUp.innerHTML = VERIFICATION.flagged_for_human_follow_up.map(f=>{
  const [name, ...rest] = f.split(' — ');
  return `<li><b>${name}</b> — ${rest.join(' — ')}</li>`;
}).join('');

document.getElementById('caveat-box').textContent = VERIFICATION.accuracy_summary.caveat;
</script>
</body>
</html>
"""

html = html.replace("__APPS_JSON__", APPS_JSON)
html = html.replace("__PATTERNS_JSON__", PATTERNS_JSON)
html = html.replace("__VERIF_JSON__", VERIF_JSON)

with open("site/index.html", "w") as f:
    f.write(html)

print("Wrote site/index.html —", len(html), "bytes")
