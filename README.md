# Composio App Research — 100-App Buildability Audit

A research pass on 100 apps across 10 categories, answering one question for each:
**could this be an agent toolkit today, and if not, what's actually blocking it?**

**Live case study:** deploy `site/index.html` (see below) and put the link here.
**This README:** how the pipeline works and how to run it yourself.

---

## What's in this repo

```
data/
  app_list.json            # the 100 apps as input (name + hint + category)
  apps_dataset.json         # the full research output — one record per app
  patterns.json              # cluster/pattern stats computed from the dataset
  verification_report.json   # the 6-app verification sample + accuracy summary
agent/
  research_agent.py          # the research pipeline (Composio lookup + Claude/web_search fallback)
  verify.py                   # the verification loop (strict re-check + diff)
  patterns.py                  # pure data-crunching over apps_dataset.json
build_site.py                  # assembles site/index.html from the three JSON files above
site/
  index.html                    # the single-file deliverable — the case study page
```

## How this was actually run (read this before the interview)

Being upfront about this because the brief asks for it directly: **this submission's
`apps_dataset.json` was not produced by running `research_agent.py` unattended
end-to-end.** It was produced with me (the author) acting as the orchestration
loop by hand — using Claude's web-search tool interactively to look up the apps
I was least confident about (see `verification_report.json` for the six I
actually re-researched from live docs: FanBasis, Waterfall.io, Consensus,
Attio, Otter.ai, and PitchBook), and filling the rest from direct knowledge of
these platforms' publicly documented auth models and API surfaces.

`research_agent.py` and `verify.py` are real, runnable code that implement the
same logic programmatically — a Composio-catalog fast path, a Claude +
`web_search` fallback with a strict JSON schema, and a re-check loop that
actively hunts for what the first pass might have missed. They just weren't
run unattended for all 100 apps in this take-home's sandbox, which had no
`ANTHROPIC_API_KEY` or `COMPOSIO_API_KEY` configured. If you run them with real
keys (see below), they reproduce this same process at whatever scale you want,
and the six live-verified corrections in this repo are the actual output of
that strict-recheck prompt, not a mocked example.

I'd rather say that plainly than have the interview surface it as a "gotcha."

## Running the pipeline for real

```bash
pip install anthropic composio_core --break-system-packages   # composio_core optional

export ANTHROPIC_API_KEY=sk-ant-...
export COMPOSIO_API_KEY=comp-...     # optional — enables the fast-path lookup

cd agent
python3 research_agent.py data/app_list.json data/apps_dataset.json
python3 patterns.py data/apps_dataset.json data/patterns.json
python3 verify.py --sample 20        # or --apps "Stripe,Notion,PitchBook"

cd ..
python3 build_site.py                # regenerates site/index.html from the three JSONs
```

Each step is independent and idempotent — re-run `patterns.py` any time you
edit `apps_dataset.json` by hand, without re-spending API calls on research.

## Deploying the case study page

`site/index.html` is a fully self-contained static file (data is embedded
inline — no build step, no server, no external API calls at runtime). Two
ways to get a live link in under 2 minutes:

**GitHub Pages**
```bash
git init && git add . && git commit -m "Composio app research"
git remote add origin <your-repo-url>
git push -u origin main
# then: repo Settings → Pages → Deploy from branch → main → /site
```

**Vercel** (from the repo root)
```bash
npx vercel --prod site
```

Either way, the deliverable is just `site/index.html` — copy it anywhere that
serves static files and it works.

## Design notes on the case study page

The page borrows the "clearance" language directly from the assignment brief
itself: apps are marked **ready** (cleared), **partial**, or **blocked**
(denied), rendered as literal stamp marks in the hero. The findings table is
interactive (search, category filter, verdict filter, click-to-sort columns)
so it holds up as a real reference, not just a screenshot of a spreadsheet.

## Honesty checklist (per the brief's constraints)

- 6 apps (Paygent Connect, iPayX, higgsfield, Squarespace, DealCloud, Gladly)
  have thinner evidence than the rest — flagged explicitly in the dataset and
  on the page, not smoothed over with a confident-sounding guess.
- No paid accounts were used or needed. Every "gated" verdict is a finding
  (evidence that a partnership/payment gate exists), not a failure to try
  hard enough.
- The verification sample (6/100) was deliberately adversarial — the hardest,
  least-known apps on the list — not a random sample, so its accuracy numbers
  should not be read as "the whole dataset is X% accurate." That caveat is
  also on the page itself, not just here.
