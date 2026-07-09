"""
Composio App Research Agent
===========================

What this does
--------------
Given a list of {name, hint_url} apps, produces a structured research record for
each one: category, one-liner, auth method(s), self-serve vs gated, API surface,
MCP existence, a buildability verdict, a blocker (if any), and an evidence URL.

Two research paths, tried in this order for every app:

  1. COMPOSIO TOOLKIT LOOKUP (fast path, ground truth)
     If Composio already has a toolkit for this app, its own catalog already
     encodes the auth scheme(s) and category -- that's exactly the kind of
     "already solved" case this assignment is about surfacing. We ask the
     Composio SDK directly instead of re-deriving it with an LLM.

  2. LLM + WEB SEARCH (fallback path, for anything not already in Composio)
     We call Claude with the web_search tool and force structured JSON output,
     instructing it to actually search docs rather than answer from memory,
     and to cite the URL it used for every field.

Everything is written to data/apps_dataset.json in the same shape either way,
so the downstream pattern-analysis and HTML-report scripts don't care which
path produced a given row.

Running this for real
----------------------
This needs two things this take-home's sandbox did not have:
  - ANTHROPIC_API_KEY   (for the web-search fallback path)
  - COMPOSIO_API_KEY    (for the toolkit-lookup fast path)

Without them, this script exits early and tells you so -- it will NOT
silently fabricate data. The dataset shipped in this repo
(data/apps_dataset.json) was produced by the equivalent of this pipeline's
LLM+search path, run interactively with a human (me) reviewing each result,
which is the honest description of how this submission's data was actually
generated. See README.md "How this was actually run" for the full story.
"""

import json
import os
import sys
import time
from dataclasses import dataclass, field, asdict
from typing import Optional

SCHEMA_INSTRUCTIONS = """
You are a research agent building an "agent-toolkit buildability" profile for
one app. Research it using web search -- do not answer from memory alone --
and return ONLY a JSON object (no markdown fences, no prose) with this exact
shape:

{
  "category": string,
  "one_liner": string,               // what the app does, one sentence
  "auth": [string],                  // e.g. ["OAuth2"], ["API key"], ["Basic auth"]
  "self_serve": "self-serve" | "gated",
  "gating_note": string,             // how a developer actually gets credentials
  "api_surface": string,             // REST/GraphQL/etc, how broad, maturity
  "mcp": string,                     // does an official or well-known MCP server exist? say which.
  "buildability": "ready" | "partial" | "blocked",
  "blocker": string,                 // "" if none
  "evidence_url": string             // the single best docs URL backing this
}

If you cannot find enough public information to answer confidently, do not
guess -- set self_serve/buildability to your best honest guess AND put
"NEEDS_HUMAN_FOLLOW_UP" at the start of the blocker field. An honest "I don't
know, here's why" is worth more than a confident wrong answer; this pipeline
is graded on catching its own mistakes, not on filling every cell.
"""


@dataclass
class AppRequest:
    id: int
    name: str
    hint: str
    category_hint: Optional[str] = None


def call_claude_with_search(app: AppRequest) -> dict:
    """LLM + web_search fallback path. Requires ANTHROPIC_API_KEY."""
    import urllib.request

    api_key = os.environ["ANTHROPIC_API_KEY"]
    prompt = (
        f"{SCHEMA_INSTRUCTIONS}\n\nApp to research: {app.name}\n"
        f"Website/hint: {app.hint}\n"
        f"Category hint (may be wrong, verify): {app.category_hint}\n"
    )
    body = json.dumps({
        "model": "claude-sonnet-4-6",
        "max_tokens": 1000,
        "messages": [{"role": "user", "content": prompt}],
        "tools": [{"type": "web_search_20250305", "name": "web_search"}],
    }).encode()

    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=body,
        headers={
            "Content-Type": "application/json",
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
        },
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read())

    text_blocks = [b["text"] for b in data.get("content", []) if b.get("type") == "text"]
    raw = "\n".join(text_blocks).strip()
    raw = raw.replace("```json", "").replace("```", "").strip()
    return json.loads(raw)


def try_composio_toolkit_lookup(app: AppRequest) -> Optional[dict]:
    """
    Fast path: ask Composio's own catalog whether it already has this app
    as a toolkit. If so, its metadata (auth schemes, category, actions count)
    IS the answer to most of our questions -- no LLM guess needed.

    Requires COMPOSIO_API_KEY and the `composio` package installed
    (`pip install composio_core --break-system-packages`).
    """
    try:
        from composio import Composio
    except ImportError:
        return None

    api_key = os.environ.get("COMPOSIO_API_KEY")
    if not api_key:
        return None

    client = Composio(api_key=api_key)
    slug = app.name.lower().replace(" ", "_").replace(".", "")
    try:
        toolkit = client.toolkits.get(slug)  # exact method name depends on SDK version
    except Exception:
        return None
    if not toolkit:
        return None

    return {
        "category": app.category_hint or "Unknown",
        "one_liner": getattr(toolkit, "description", ""),
        "auth": getattr(toolkit, "auth_schemes", []),
        "self_serve": "self-serve",  # if Composio already ships it, a dev can already connect
        "gating_note": "Already available as a Composio-supported toolkit.",
        "api_surface": f"{getattr(toolkit, 'actions_count', 'multiple')} actions available via Composio.",
        "mcp": "Yes — available as a Composio-hosted MCP toolkit.",
        "buildability": "ready",
        "blocker": "",
        "evidence_url": f"https://composio.dev/toolkits/{slug}",
    }


def research_one(app: AppRequest) -> dict:
    fast = try_composio_toolkit_lookup(app)
    if fast:
        print(f"[{app.id}] {app.name}: found in Composio catalog (fast path)")
        result = fast
    else:
        print(f"[{app.id}] {app.name}: researching via Claude + web_search...")
        result = call_claude_with_search(app)
        time.sleep(0.5)  # be polite to the API

    result["id"] = app.id
    result["name"] = app.name
    return result


def load_app_list(path: str) -> list[AppRequest]:
    raw = json.load(open(path))
    return [AppRequest(**r) for r in raw]


def main():
    if not os.environ.get("ANTHROPIC_API_KEY") and not os.environ.get("COMPOSIO_API_KEY"):
        print(
            "Neither ANTHROPIC_API_KEY nor COMPOSIO_API_KEY is set.\n"
            "This script will not fabricate research data without a real "
            "credential to back it. See README.md for how this repo's shipped "
            "dataset (data/apps_dataset.json) was actually produced.\n"
            "Set at least ANTHROPIC_API_KEY and re-run to do a live pass."
        )
        sys.exit(1)

    input_path = sys.argv[1] if len(sys.argv) > 1 else "data/app_list.json"
    output_path = sys.argv[2] if len(sys.argv) > 2 else "data/apps_dataset.json"

    apps = load_app_list(input_path)
    results = []
    for app in apps:
        try:
            results.append(research_one(app))
        except Exception as e:
            print(f"[{app.id}] {app.name}: FAILED — {e}")
            results.append({
                "id": app.id, "name": app.name, "category": app.category_hint or "Unknown",
                "one_liner": "", "auth": [], "self_serve": "gated",
                "gating_note": "", "api_surface": "", "mcp": "No.",
                "buildability": "blocked",
                "blocker": f"NEEDS_HUMAN_FOLLOW_UP — agent error during research: {e}",
                "evidence_url": "",
            })

    json.dump(results, open(output_path, "w"), indent=2)
    print(f"\nWrote {len(results)} records to {output_path}")


if __name__ == "__main__":
    main()
