#!/usr/bin/env python3
"""Generate a self-hosted GitHub contribution calendar SVG."""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import pathlib
import urllib.request


GRAPHQL_URL = "https://api.github.com/graphql"
QUERY = """
query($login: String!, $from: DateTime!, $to: DateTime!) {
  user(login: $login) {
    contributionsCollection(from: $from, to: $to) {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            contributionLevel
            date
          }
        }
      }
    }
  }
}
"""
COLORS = {
    "NONE": "#ebedf0",
    "FIRST_QUARTILE": "#9be9a8",
    "SECOND_QUARTILE": "#40c463",
    "THIRD_QUARTILE": "#30a14e",
    "FOURTH_QUARTILE": "#216e39",
}


def fetch_calendar(login: str, token: str) -> dict:
    now = dt.datetime.now(dt.timezone.utc)
    variables = {
        "login": login,
        "from": (now - dt.timedelta(days=365)).isoformat(),
        "to": now.isoformat(),
    }
    payload = json.dumps({"query": QUERY, "variables": variables}).encode()
    request = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "prafullkherde-profile-contributions",
        },
        method="POST",
    )
    with urllib.request.urlopen(request) as response:
        result = json.load(response)
    if result.get("errors"):
        raise RuntimeError(result["errors"])
    user = result.get("data", {}).get("user")
    if not user:
        raise RuntimeError(f"GitHub user was not found: {login}")
    return user["contributionsCollection"]


def render_svg(calendar: dict, login: str) -> str:
    weeks = calendar["contributionCalendar"]["weeks"]
    total = calendar["contributionCalendar"]["totalContributions"]
    cell = 12
    gap = 3
    left = 36
    top = 30
    width = left + len(weeks) * (cell + gap) + 10
    height = top + 7 * (cell + gap) + 24
    cells = []
    for column, week in enumerate(weeks):
        for row, day in enumerate(week["contributionDays"]):
            x = left + column * (cell + gap)
            y = top + row * (cell + gap)
            title = html.escape(
                f'{day["date"]}: {day["contributionCount"]} contribution'
                f'{"s" if day["contributionCount"] != 1 else ""}'
            )
            color = COLORS[day["contributionLevel"]]
            cells.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" '
                f'rx="2" fill="{color}"><title>{title}</title></rect>'
            )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" role="img"
  aria-labelledby="title desc" viewBox="0 0 {width} {height}">
  <title id="title">{html.escape(login)} GitHub contributions</title>
  <desc id="desc">{total} contributions in the last year</desc>
  <rect width="100%" height="100%" rx="8" fill="#ffffff"/>
  <text x="12" y="18" font-family="Arial, sans-serif" font-size="12"
    fill="#24292f">{total} contributions in the last year</text>
  {''.join(cells)}
</svg>
"""


def main() -> None:
    login = os.environ.get("CONTRIBUTION_LOGIN")
    token = os.environ.get("GITHUB_TOKEN")
    if not login or not token:
        raise RuntimeError("CONTRIBUTION_LOGIN and GITHUB_TOKEN are required")
    output = pathlib.Path(
        os.environ.get("CONTRIBUTION_OUTPUT", "assets/contributions.svg")
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render_svg(fetch_calendar(login, token), login), encoding="utf-8")


if __name__ == "__main__":
    main()
