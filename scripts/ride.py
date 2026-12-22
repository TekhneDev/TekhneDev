"""Draws the last year of GitHub contributions as a road and rides a motorcycle over it.

Usage: GITHUB_TOKEN=... python scripts/ride.py <login> <output-dir>
Only uses the standard library, so the workflow has nothing to install.
"""

import json
import math
import os
import sys
import urllib.request
from pathlib import Path

QUERY = """query($login:String!){user(login:$login){contributionsCollection{
contributionCalendar{totalContributions weeks{contributionDays{date weekday
contributionCount contributionLevel}}}}}}"""
LEVELS = {
    "NONE": "#241e45",
    "FIRST_QUARTILE": "#2b4f73",
    "SECOND_QUARTILE": "#3a86a8",
    "THIRD_QUARTILE": "#5ab4d6",
    "FOURTH_QUARTILE": "#79dafa",
}
INK, MUTED, CYAN, PINK = "#f4f2fb", "#aba4cc", "#79dafa", "#ff7fa3"
TEXTS = {
    "en": ("contributions in the last year. The road is my commit history.", "redrawn daily"),
    "pt": ("contribuições no último ano. A estrada é o meu histórico de commits.", "redesenhado todo dia"),
}
WIDTH, HEIGHT = 1160, 420
LEFT, STEP, CELL = 50, 20, 15
BASE, RELIEF, GRID_TOP = 236, 74, 258
SECONDS, SCALE = 24, 0.5
HEAD_START = 7  # seconds already ridden when the image loads
REAR, FRONT = -72 * SCALE, 78 * SCALE


def fetch(login: str) -> dict:
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            "User-Agent": "contribution-ride",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        body = json.load(response)
    if body.get("errors"):
        raise SystemExit(f"GitHub API error: {body['errors']}")
    return body["data"]["user"]["contributionsCollection"]["contributionCalendar"]


def road(totals: list[int]):
    """Height of the road at any x: weekly totals, smoothed so a wheel can follow them."""
    top = math.sqrt(max(totals) or 1)
    raw = [math.sqrt(t) / top for t in totals]
    kernel = [(d, math.exp(-(d**2) / 4.5)) for d in range(-4, 5)]
    smooth = []
    for i in range(len(raw)):
        pairs = [(raw[i + d], w) for d, w in kernel if 0 <= i + d < len(raw)]
        smooth.append(sum(v * w for v, w in pairs) / sum(w for _, w in pairs))

    def height(x: float) -> float:
        position = min(max((x - LEFT - CELL / 2) / STEP, 0), len(smooth) - 1)
        i = min(int(position), len(smooth) - 2)
        t = position - i
        t = t * t * (3 - 2 * t)
        return BASE - RELIEF * (smooth[i] * (1 - t) + smooth[i + 1] * t)

    return height


def draw(calendar: dict, language: str) -> str:
    caption, footer = TEXTS[language]
    weeks = calendar["weeks"]
    totals = [sum(d["contributionCount"] for d in w["contributionDays"]) for w in weeks]
    height = road(totals)
    end = LEFT + STEP * len(weeks)
    start_x, end_x = -120, WIDTH + 130

    def pose(x: float) -> str:
        rear, front = height(x + REAR), height(x + FRONT)
        share = -REAR / (FRONT - REAR)
        angle = math.degrees(math.atan2(front - rear, FRONT - REAR))
        y = rear + (front - rear) * share - 1.5
        return f"translate({x:.1f}px,{y:.1f}px) rotate({angle:.1f}deg) scale({SCALE})"

    steps = 120
    ride = "".join(
        f"{100 * i / steps:.2f}%{{transform:{pose(start_x + (end_x - start_x) * i / steps)}}}"
        for i in range(steps + 1)
    )
    line = " ".join(f"{x},{height(x):.1f}" for x in range(0, WIDTH + 1, 5))
    cells = []
    for i, week in enumerate(weeks):
        x = LEFT + STEP * i
        delay = SECONDS * (x - start_x) / (end_x - start_x) - HEAD_START
        days = "".join(
            f'<rect x="{x}" y="{GRID_TOP + d["weekday"] * 18}" width="{CELL}" height="{CELL}" '
            f'rx="3" fill="{LEVELS[d["contributionLevel"]]}"/>'
            for d in week["contributionDays"]
        )
        cells.append(f'<g class="w" style="animation-delay:{delay:.2f}s">{days}</g>')
    total = f"{calendar['totalContributions']:,}"
    if language == "pt":
        total = total.replace(",", ".")
    rider = Path(__file__).with_name("rider.svgfrag").read_text(encoding="utf-8")
    resting = pose(LEFT + STEP * len(weeks) * 0.62)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="{total} {caption}">
<style>text{{font-family:"Segoe UI",-apple-system,"Helvetica Neue",Arial,sans-serif}}
.bk{{transform:{resting};animation:bk {SECONDS}s linear -{HEAD_START}s infinite}}@keyframes bk{{{ride}}}
.w{{animation:w {SECONDS}s linear infinite}}@keyframes w{{0%{{filter:brightness(1)}}1%{{filter:brightness(1.9)}}7%,100%{{filter:brightness(1)}}}}
.wh{{animation:wh 1.2s linear infinite}}@keyframes wh{{to{{transform:rotate(360deg)}}}}
.hair,.scarf,.tail{{transform-box:fill-box;transform-origin:100% 40%;animation:fl .8s ease-in-out infinite alternate}}@keyframes fl{{from{{transform:rotate(-4deg)}}to{{transform:rotate(5deg)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<defs><clipPath id="card"><rect x="6" y="6" width="{WIDTH - 12}" height="{HEIGHT - 12}" rx="12"/></clipPath></defs>
<rect x="6" y="6" width="{WIDTH - 12}" height="{HEIGHT - 12}" rx="12" fill="#1a1631" stroke="#3b3363" stroke-width="1.5"/>
<g clip-path="url(#card)"><polygon points="0,{HEIGHT} {line} {WIDTH},{HEIGHT}" fill="#1f1940"/><polyline points="{line}" fill="none" stroke="{CYAN}" stroke-width="3" stroke-linejoin="round"/>{''.join(cells)}
<g class="bk" fill="none" stroke-linecap="round" stroke-linejoin="round">{rider}</g></g>
<text x="34" y="52" font-size="28" font-weight="600" fill="{INK}">{total} <tspan font-size="20" font-weight="400" fill="{MUTED}">{caption}</tspan></text>
<text x="{end - STEP + CELL}" y="403" text-anchor="end" font-size="16" fill="{MUTED}">{footer}</text>
</svg>
"""


if __name__ == "__main__":
    login, output = sys.argv[1], Path(sys.argv[2])
    output.mkdir(parents=True, exist_ok=True)
    calendar = fetch(login)
    for language, name in (("en", "ride.svg"), ("pt", "ride.pt.svg")):
        (output / name).write_text(draw(calendar, language), encoding="utf-8")
