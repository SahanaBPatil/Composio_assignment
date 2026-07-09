"""
Computes the cluster/pattern statistics that power the case-study page.
Pure data crunching, no API calls — safe to re-run any time apps_dataset.json changes.

Usage: python3 patterns.py [dataset_path] [output_path]
"""
import json
import sys
import collections


def normalize_auth(auth_list):
    out = set()
    for a in auth_list:
        a = a.split(" (")[0]
        if "OAuth2" in a:
            out.add("OAuth2")
        elif "API key" in a or "API token" in a or "PAT" in a or "Access token" in a:
            out.add("API key/token")
        elif "Basic" in a:
            out.add("Basic auth")
        elif "Bot token" in a:
            out.add("Bot token")
        elif "N/A" in a:
            out.add("N/A (no hosted API)")
        elif "Unclear" in a:
            out.add("Unclear")
        else:
            out.add("Other")
    return out


def main():
    dataset_path = sys.argv[1] if len(sys.argv) > 1 else "data/apps_dataset.json"
    output_path = sys.argv[2] if len(sys.argv) > 2 else "data/patterns.json"

    data = json.load(open(dataset_path))
    n = len(data)

    buildability = collections.Counter(d["buildability"] for d in data)
    self_serve = collections.Counter(d["self_serve"] for d in data)

    auth_counter = collections.Counter()
    for d in data:
        for a in normalize_auth(d["auth"]):
            auth_counter[a] += 1

    mcp_yes = [d["name"] for d in data if d["mcp"].startswith("Yes")]

    cat_serve = collections.defaultdict(lambda: collections.Counter())
    cat_build = collections.defaultdict(lambda: collections.Counter())
    for d in data:
        cat_serve[d["category"]][d["self_serve"]] += 1
        cat_build[d["category"]][d["buildability"]] += 1

    blocker_themes = collections.Counter()
    for d in data:
        b = d["blocker"].lower()
        if not b:
            continue
        if "enterprise" in b or "sales" in b or "contract" in b or "partner" in b:
            blocker_themes["Enterprise sales / partner gate"] += 1
        elif "review" in b or "approval" in b:
            blocker_themes["App/developer review process"] += 1
        elif "paid" in b or "plan" in b:
            blocker_themes["Paid-plan gate on API access"] += 1
        elif "not a hosted" in b or "cli" in b or "local" in b:
            blocker_themes["Not actually a hosted API (CLI/local tool)"] += 1
        elif "needs_human_follow_up" in b or "insufficient" in b or "unclear" in b:
            blocker_themes["Insufficient public docs — flagged, not guessed"] += 1
        else:
            blocker_themes["Other"] += 1

    output = {
        "total_apps": n,
        "buildability": dict(buildability),
        "self_serve": dict(self_serve),
        "auth_methods": dict(auth_counter),
        "mcp_count": len(mcp_yes),
        "mcp_apps": mcp_yes,
        "category_self_serve": {k: dict(v) for k, v in cat_serve.items()},
        "category_buildability": {k: dict(v) for k, v in cat_build.items()},
        "blocker_themes": dict(blocker_themes),
    }
    json.dump(output, open(output_path, "w"), indent=2)
    print(f"Wrote pattern analysis to {output_path}")
    print(json.dumps(output, indent=2)[:2000])


if __name__ == "__main__":
    main()
