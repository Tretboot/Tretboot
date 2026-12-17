"""Generate a self-hosted SVG GitHub profile stats card with zero external dependencies."""

from __future__ import annotations

import html
import json
import os
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

USERNAME = os.environ.get("GITHUB_USERNAME", "Tretboot")
TOKEN = os.environ.get("GITHUB_TOKEN", "").strip()
OUT_PATH = Path(__file__).resolve().parent.parent / "assets" / "stats.svg"

LANG_COLORS: dict[str, str] = {
    "Python": "#3572A5",
    "JavaScript": "#f1e05a",
    "TypeScript": "#3178c6",
    "C": "#555555",
    "C++": "#f34b7d",
    "Assembly": "#6E4C13",
    "GDScript": "#355570",
    "Rust": "#dea584",
    "Shell": "#89e051",
    "HTML": "#e34c26",
    "CSS": "#563d7c",
}

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    repositories(first: 100, privacy: PUBLIC, ownerAffiliations: OWNER) {
      totalCount
      nodes {
        isFork
        stargazerCount
        primaryLanguage { name color }
      }
    }
    contributionsCollection {
      totalCommitContributions
      restrictedContributionsCount
    }
    pullRequests {
      totalCount
    }
    mergedPRs: pullRequests(states: MERGED) {
      totalCount
    }
    issues {
      totalCount
    }
  }
}
"""


def _request(url: str, *, data: bytes | None = None) -> dict:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile-stats",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = Request(url, data=data, headers=headers)
    with urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_stats() -> dict:
    if TOKEN:
        payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": USERNAME}}).encode("utf-8")
        res = _request("https://api.github.com/graphql", data=payload)
        user = res["data"]["user"]
        repos = user["repositories"]["nodes"]
        own_repos = [r for r in repos if not r["isFork"]]
        stars = sum(int(r["stargazerCount"]) for r in repos)
        langs: Counter[str] = Counter()
        colors: dict[str, str] = {}
        for r in own_repos:
            pl = r.get("primaryLanguage")
            if pl and pl.get("name"):
                langs[pl["name"]] += 1
                if pl.get("color"):
                    colors[pl["name"]] = pl["color"]
        contrib = user["contributionsCollection"]
        commits = int(contrib["totalCommitContributions"]) + int(contrib["restrictedContributionsCount"])
        return {
            "public_repos": int(user["repositories"]["totalCount"]),
            "own_repos": len(own_repos),
            "stars": stars,
            "commits_year": commits,
            "prs_total": int(user["pullRequests"]["totalCount"]),
            "prs_merged": int(user["mergedPRs"]["totalCount"]),
            "issues_total": int(user["issues"]["totalCount"]),
            "top_langs": langs.most_common(5),
            "colors": colors,
        }

    # Unauthenticated REST fallback
    user = _request(f"https://api.github.com/users/{USERNAME}")
    repos = _request(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner")
    own_repos = [r for r in repos if not r.get("fork")]
    stars = sum(int(r.get("stargazers_count", 0)) for r in repos)
    langs = Counter(r["language"] for r in own_repos if r.get("language"))
    return {
        "public_repos": int(user.get("public_repos", len(repos))),
        "own_repos": len(own_repos),
        "stars": stars,
        "commits_year": None,
        "prs_total": None,
        "prs_merged": None,
        "issues_total": None,
        "top_langs": langs.most_common(5),
        "colors": {},
    }


def render_svg(stats: dict) -> str:
    width, height = 560, 215
    updated = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    commits_txt = str(stats["commits_year"]) if stats["commits_year"] is not None else "—"
    prs_txt = (
        f"{stats['prs_total']} ({stats['prs_merged']} merged)"
        if stats["prs_total"] is not None
        else "—"
    )
    issues_txt = str(stats["issues_total"]) if stats["issues_total"] is not None else "—"

    rows = [
        ("Commits (12m)", commits_txt, "#58a6ff"),
        ("Pull Requests", prs_txt, "#3fb950"),
        ("Issues", issues_txt, "#d29922"),
        ("Public Repos", f"{stats['public_repos']} ({stats['own_repos']} original)", "#a371f7"),
        ("Total Stars", str(stats["stars"]), "#f0883e"),
    ]

    row_svg = []
    for i, (label, val, accent) in enumerate(rows):
        y = 74 + i * 24
        row_svg.append(
            f'<circle cx="28" cy="{y - 4}" r="3.5" fill="{accent}"/>'
            f'<text x="42" y="{y}" class="label">{html.escape(label)}</text>'
            f'<text x="275" y="{y}" class="value" text-anchor="end">{html.escape(val)}</text>'
        )

    top_langs = stats["top_langs"]
    total_lang_repos = sum(count for _, count in top_langs) or 1
    bar_x, bar_y, bar_w, bar_h = 315, 64, 215, 10
    bar_segments = []
    legend_items = []
    cursor = float(bar_x)
    for idx, (lang, count) in enumerate(top_langs):
        pct = count / total_lang_repos
        seg_w = max(4.0, bar_w * pct)
        if idx == len(top_langs) - 1:
            seg_w = max(0.0, (bar_x + bar_w) - cursor)
        color = stats["colors"].get(lang) or LANG_COLORS.get(lang, "#8b949e")
        bar_segments.append(
            f'<rect x="{cursor:.1f}" y="{bar_y}" width="{seg_w:.1f}" height="{bar_h}" fill="{color}"/>'
        )
        cursor += seg_w

        ly = 98 + idx * 20
        legend_items.append(
            f'<circle cx="321" cy="{ly - 4}" r="4" fill="{color}"/>'
            f'<text x="333" y="{ly}" class="lang">{html.escape(lang)}</text>'
            f'<text x="530" y="{ly}" class="lang-pct" text-anchor="end">{pct * 100:.0f}%</text>'
        )

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(USERNAME)} GitHub Stats">
  <defs>
    <clipPath id="bar-clip">
      <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5" ry="5"/>
    </clipPath>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0d1117"/>
      <stop offset="100%" stop-color="#161b22"/>
    </linearGradient>
  </defs>
  <style>
    .title {{ font: 700 16px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #f0f6fc; }}
    .sub {{ font: 500 11px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #8b949e; }}
    .section {{ font: 600 12px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #c9d1d9; }}
    .label {{ font: 500 13px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #c9d1d9; }}
    .value {{ font: 700 13px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #f0f6fc; }}
    .lang {{ font: 500 12px -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #c9d1d9; }}
    .lang-pct {{ font: 600 12px ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; fill: #8b949e; }}
  </style>

  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="10" ry="10" fill="url(#bg)" stroke="#30363d"/>

  <text x="24" y="34" class="title">{html.escape(USERNAME)} · GitHub Stats</text>
  <text x="{width - 24}" y="34" class="sub" text-anchor="end">Updated {updated}</text>
  <line x1="24" y1="46" x2="{width - 24}" y2="46" stroke="#21262d" stroke-width="1"/>

  {"".join(row_svg)}

  <line x1="295" y1="56" x2="295" y2="{height - 22}" stroke="#21262d" stroke-width="1"/>

  <text x="{bar_x}" y="58" class="section">Top Languages (original repos)</text>
  <rect x="{bar_x}" y="{bar_y}" width="{bar_w}" height="{bar_h}" rx="5" ry="5" fill="#21262d"/>
  <g clip-path="url(#bar-clip)">
    {"".join(bar_segments)}
  </g>
  {"".join(legend_items)}
</svg>
"""


def main() -> None:
    stats = fetch_stats()
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(render_svg(stats), encoding="utf-8")
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
