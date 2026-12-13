"""Build the public 365-day GitHub calendar as a pixel-art coast."""

import json
import os
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.request import Request, urlopen
from xml.etree import ElementTree


OUTPUT = Path(__file__).resolve().parents[1] / "assets/aizaki/world.svg"
LEVELS = ("NONE", "FIRST_QUARTILE", "SECOND_QUARTILE", "THIRD_QUARTILE", "FOURTH_QUARTILE")
QUERY = """
query Calendar($start: DateTime!, $end: DateTime!) {
  user(login: "heyIsaac") {
    contributionsCollection(from: $start, to: $end) {
      contributionCalendar { weeks { contributionDays { date contributionLevel } } }
    }
  }
}
"""


class PublicCalendar(HTMLParser):
    """Read the public grid for local builds without an API token."""

    def __init__(self):
        super().__init__()
        self.days = []

    def handle_starttag(self, tag, attrs):
        cell = dict(attrs)
        if tag == "td" and "data-date" in cell and "data-level" in cell:
            self.days.append((date.fromisoformat(cell["data-date"]), int(cell["data-level"])))


def fetch_days(start, now):
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        calendar = PublicCalendar()
        with urlopen("https://github.com/users/heyIsaac/contributions", timeout=30) as response:
            calendar.feed(response.read().decode())
        return calendar.days

    variables = {"start": f"{start}T00:00:00Z", "end": now.strftime("%Y-%m-%dT%H:%M:%SZ")}
    request = Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": variables}).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"},
    )
    with urlopen(request, timeout=30) as response:
        payload = json.load(response)
    if payload.get("errors"):
        raise ValueError("GitHub returned an incomplete GraphQL response")
    calendar = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    return [
        (date.fromisoformat(day["date"]), LEVELS.index(day["contributionLevel"]))
        for week in calendar["weeks"]
        for day in week["contributionDays"]
    ]


def validate(days, start):
    days = sorted(days)
    dates = [day for day, _ in days]
    if dates != [start + timedelta(days=i) for i in range(365)]:
        raise ValueError("Expected exactly 365 consecutive days ending today (UTC)")
    if any(level not in range(5) for _, level in days):
        raise ValueError("Invalid contribution level")
    return days


# Each tile has a different silhouette as well as a different luminance.
TILES = """
<g id="t0"><path fill="#382b65" d="M0 0h19v19H0z"/><path fill="#554387" d="M4 8h6v2h5v2H8v-2H4z"/></g>
<g id="t1"><path fill="#d98b72" d="M0 0h19v19H0z"/><path fill="#ffd29d" d="M0 0h19v13H0z"/><path fill="#d98b72" d="M4 5h3v2H4zm8 3h3v2h-3z"/></g>
<g id="t2"><path fill="#366a67" d="M0 0h19v19H0z"/><path fill="#58b69a" d="M0 0h19v15H0z"/><path fill="#173940" d="M3 5h5v3h3V5h5v5h-5v4H8v-4H3z"/></g>
<g id="t3"><path fill="#488655" d="M0 0h19v19H0z"/><path fill="#bdf567" d="M0 0h19v15H0z"/><path fill="#36684b" d="M3 12V7h3V4h7v3h3v5z"/></g>
<g id="t4"><path fill="#af436d" d="M0 0h19v19H0z"/><path fill="#ff86bb" d="M0 0h19v15H0z"/><path fill="#fff4cd" d="M7 2h5v4h4v5h-4v4H7v-4H3V6h4z"/><path fill="#942e65" d="M7 6h5v5H7z"/></g>
"""

COAST = """
<rect width="1200" height="380" fill="#1b1535"/>
<path fill="#37245e" d="M0 0h1200v153H0z"/>
<path fill="#593987" d="M0 60h1200v93H0z"/>
<path fill="#9358ac" d="M0 92h1200v61H0z"/>
<path fill="#e78899" d="M0 121h1200v32H0z"/>
<path fill="#ffd28d" d="M828 29h45v6h12v7h8v10h6v11h5v31h-5v10h-6v9h-8v7h-12v5h-45v-5h-12v-7h-8v-9h-6V94h-5V63h5V52h6V42h8v-7h12z"/>
<path fill="#ffad82" d="M797 82h107v5H797zm6 17h95v6h-95zm11 12h74v6h-74z"/>
<g fill="#d8a6ee">
  <path d="M135 74h26V64h12V54h28v6h12v9h25v5h32v5H135zm454 15h43V78h23v-9h36v6h15v9h22v5h20v4H589z"/>
  <path d="M962 54h43v-7h12v-7h27v7h18v5h36v5H962z"/>
</g>
<g fill="#fff2d2" class="stars">
  <path d="M78 20h5v8h8v5h-8v8h-5v-8h-8v-5h8zM539 41h4v6h6v4h-6v6h-4v-6h-6v-4h6zM1108 72h4v7h7v4h-7v7h-4v-7h-7v-4h7z"/>
  <path d="M35 54h4v4h-4zM214 24h4v4h-4zM314 64h4v4h-4zM470 16h4v4h-4zM634 21h4v4h-4zM753 46h4v4h-4zM937 22h4v4h-4zM1160 36h4v4h-4z"/>
</g>
<path fill="#65408b" d="M0 139v-20h63v-11h77v12h37v-7h21v-13h33v-9h19v27h16V82h30v33h27v-11h22V87h13v17h35v24h52v-8h28v-12h36v19h54v8h85v-9h34v-12h29v-11h23v13h18v7h29v10h95v-6h92v-10h52v-12h65v-7h95v54H0z"/>
<path fill="#281d4b" d="M0 159V93h26v-8h21v25h18v-9h32v26h17V96h24v23h30v12h28v-8h11v-17h19v16h18v8h45v-9h22v16h52v-9h38v-9h15v-6h25v14h33v12h40v-8h40v-9h46v13h60v9h95v-7h26v-5h35v8h102v-9h74v-8h63v-8h58v-6h45v-5h42v55z"/>
<path fill="#fcca9f" d="M13 108h5v5h-5zm18-11h5v5h-5zm43 14h6v6h-6zm12 0h6v6h-6zm35-6h6v6h-6zm0 12h6v6h-6zm91-5h6v6h-6zm211 10h6v6h-6zm107 16h6v6h-6zm13 0h6v6h-6z"/>
<g transform="translate(1018 38)">
  <path fill="#251741" d="M0 90h68v-9h-8V46h-5V23h6v-8h-9V7H39V0H29v7H16v8H7v8h6v23H8v35H0z"/>
  <path fill="#fff1c9" d="M17 49h34v35H17zM21 24h26v16H21z"/>
  <path fill="#ff7a85" d="M17 60h34v13H17zm4-47h26v5H21z"/>
  <path fill="#ffc352" d="M30 24h8v16h-8z"/>
  <path class="beam" fill="#fff0b0" opacity=".32" d="M17 27v10l-184 31V16z"/>
</g>
<path fill="#121128" d="M0 160v-13h147v-5h172v-7h118v5h101v6h91v6h337v-8h69v-7h59v-6h106v29z"/>
<path fill="#aff175" d="M0 150h147v-5h172v-7h118v5h101v6h91v4h-96v-5H432v-5H324v7H152v5H0zM966 147h69v-7h59v-6h106v5h-101v6h-59v7h-74z"/>
<g transform="translate(326 43)">
  <g class="cat">
    <path fill="#19132c" d="M0 0h15v5h10v5h10v5h30v-5h10V5h10V0h15v25h5v55h-5v5H85v10H65v-5H40v5H20V85H5v-5H0z"/>
    <path fill="#fff1cd" d="M5 5h5v5h10v5h10v5h40v-5h10v-5h10V5h5v25h5v45h-5v5H80v10H70v-5H35v5H25V80H10v-5H5z"/>
    <path fill="#ff859e" d="M10 15h5v5h5v5H10zm70 5h5v-5h5v10H80z"/>
    <path fill="#ffc593" d="M10 70h85v10H10z"/>
    <path fill="#17132b" d="M20 30h65v5h5v30h-5v5H20v-5h-5V35h5z"/>
    <path fill="#c8fb71" d="M30 45h5v-5h5v5h5v5H30zm30 0h5v-5h5v5h5v5H60zM45 55h5v5h5v-5h5v5h-5v5h-5v-5h-5z"/>
    <path fill="#ff859e" d="M25 55h10v5H25zm45 0h10v5H70z"/>
  </g>
</g>
"""


def render(days):
    start, end = days[0][0], days[-1][0]
    svg = [f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1200 380" width="1200" height="380" role="img" shape-rendering="crispEdges">
<title>heyIsaac · {start} — {end} · UTC</title>
<style>
@media (prefers-reduced-motion:no-preference){{
  .cat{{animation:hop 2.6s steps(5) infinite}}
  .stars{{animation:twinkle 3s steps(4) infinite}}
  .beam{{animation:sweep 4s ease-in-out infinite}}
}}
@keyframes hop{{45%{{transform:translateY(-10px)}}}}
@keyframes twinkle{{50%{{opacity:.45}}}}
@keyframes sweep{{50%{{opacity:.08}}}}
</style>
<defs><clipPath id="frame"><rect width="1200" height="380" rx="22"/></clipPath>{TILES}</defs>
<g clip-path="url(#frame)">{COAST}
<g id="calendar">"""]
    first_row = (start.weekday() + 1) % 7
    for index, (_, intensity) in enumerate(days):
        week, weekday = divmod(first_row + index, 7)
        svg.append(f'<use xlink:href="#t{intensity}" x="{18 + 22*week}" y="{171 + 22*weekday}"/>')
    svg.append(f"""</g>
<text x="20" y="358" fill="#efe4ff" font-family="monospace" font-size="21" shape-rendering="auto">{start} — {end} UTC</text>
<path stroke="#a98edf" stroke-width="3" d="M998 350h16m159 0h16m-8-8v16"/>
""")
    for level in range(5):
        svg.append(f'<use xlink:href="#t{level}" x="{1028 + 28*level}" y="341"/>')
    svg.append("</g></svg>\n")
    result = "\n".join(svg)
    ElementTree.fromstring(result)
    return result


def main():
    now = datetime.now(timezone.utc)
    start = now.date() - timedelta(days=364)
    days = validate(fetch_days(start, now), start)
    result = render(days)
    with NamedTemporaryFile("w", dir=OUTPUT.parent, encoding="utf-8", newline="\n", delete=False) as temp:
        temp.write(result)
    Path(temp.name).replace(OUTPUT)


if __name__ == "__main__":
    main()
