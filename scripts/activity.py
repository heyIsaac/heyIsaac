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

FORTALEZA = timezone(timedelta(hours=-3))

# Sky bands, sun/moon, distant towers, lit façade, windows, water and reflection.
PALETTES = {
    "dawn": ("#6554a7", "#cb82ba", "#ffaea4", "#ffddab", "#fff6b7", "#a56394",
             "#6c4479", "#ffdbad", "#5a64aa", "#f7a9ac"),
    "day": ("#3497ca", "#51c1df", "#89e0e2", "#c6f4d3", "#fff4a2", "#5295ad",
            "#497395", "#b5efea", "#2596b4", "#c2ffed"),
    "dusk": ("#483271", "#ac58aa", "#ff7b93", "#ffbc89", "#ffda77", "#934f99",
             "#563679", "#ffcb9d", "#764eaa", "#ffab91"),
    "night": ("#181634", "#2b225e", "#493588", "#7c51a5", "#ffe5b2", "#503782",
              "#3e2b71", "#ffbe7c", "#352d70", "#aa8bde"),
}

MOTION = """
@media (prefers-reduced-motion:no-preference) {
  .wander {animation:walk 22s steps(145) infinite alternate}
  .wander .cat {animation:hop 1.3s steps(5) infinite}
  .dream {animation:dream 4s steps(8) infinite}
  .stars {animation:twinkle 3s steps(4) infinite}
  .meteor {animation:shoot 19s linear infinite}
  .beam {animation:sweep 4s ease-in-out infinite}
  .breeze {animation:drift 25s steps(39) infinite alternate}
  .fronds {animation:sway 3.4s steps(4) infinite alternate}
  .sea {animation:wave 4s steps(9) infinite alternate}
  .foam {animation:wave 3s steps(7) -2s infinite alternate-reverse}
  .van {animation:drive 22s linear -15s infinite}
  .showers {animation:rain 1.2s steps(10) infinite}
}
@keyframes walk {to{transform:translateX(445px)}}
@keyframes hop {45%{transform:translateY(-7px)}}
@keyframes dream {0%,100%{opacity:0} 25%,70%{opacity:1} 100%{transform:translate(10px,-17px)}}
@keyframes twinkle {50%{opacity:.42}}
@keyframes shoot {0%,93%{opacity:0}94%{opacity:1}100%{opacity:0;transform:translate(-200px,82px)}}
@keyframes sweep {50%{opacity:.06}}
@keyframes drift {to{transform:translateX(100px)}}
@keyframes sway {to{transform:skewX(-7deg)}}
@keyframes wave {to{transform:translateX(22px)}}
@keyframes drive {from{transform:translateX(-1000px)}to{transform:translateX(380px)}}
@keyframes rain {to{transform:translateY(32px)}}
"""

PALM = """
<g id="palm">
  <path fill="#20173f" d="M-6 0h12v24h6v21h6v51H0V49h-4V28h-2z"/>
  <path fill="#995176" d="M0 18h6v11H0zm6 21h6v7H6zm0 18h6v8H6zm0 18h6v8H6z"/>
  <g class="fronds">
    <path fill="#181532" d="M-58 14h7V2h12v-8h25v-4h-13v-7h-9v-9h18v6h12v10h6v-19h7v-7h15v8h-8v14H8v7h11v-9h20v6h10v8H27v6h-9v4h22v6h9v9h6v11H40v-8H28v-7H14v11H7V17H-6v11h-6v8h-12V21h5v-9h-12v8h-15v10h-12z"/>
    <path fill="#3e9186" d="M-51 8h12V2h18v6h-16v6h-14zm31-28h8v6h-8zm27-9h7v8H7zm12 20h20v6H19zm5 23h16v7H24zm-43 10h6v7h-6z"/>
    <path fill="#9bd778" d="M-39 2h13v5h-13zM27-9h10v5H27z"/>
  </g>
</g>
"""

FRONT = """
<g transform="translate(998 62)">
  <path class="beam" fill="#fff5c8" opacity=".38" d="M25 25v9l-245 36V2z"/>
  <path fill="#1d163e" d="M0 104V87h8V62h6V39H7v-6h6V15h-3V9h8V5h12V0h6v5h12v4h9v6h-3v18h7v6h-9v23h6v25h8v17z"/>
  <path fill="#fff1c9" d="M15 67h36v22H15zm5-28h26v22H20zm0-24h26v18H20z"/>
  <path fill="#ff757c" d="M15 66h36v11H15zM20 40h26v9H20zM18 9h30v5H18z"/>
  <path fill="#ffa34a" d="M28 17h11v14H28z"/>
  <path fill="#221d42" d="M29 81h9v9h-9zM29 52h9v6h-9z"/>
</g>
<path fill="#211943" d="M925 177v-7h34v-6h17v-8h43v-5h74v6h107v20z"/>
<path fill="#b3e68d" d="M960 164h16v-6h44v-5h63v5h-59v6h-43v5h-21z"/>
<path fill="#1a1337" d="M0 213h1200v53H0z"/>
<path fill="#8361c0" d="M0 211h1200v5H0z"/>
<path stroke="#bcc2fc" stroke-width="3" stroke-dasharray="34 28" d="M0 228h1200"/>
<g transform="translate(920 197)">
  <g class="van">
    <path fill="#1b1436" d="M0 0h46v6h11v9h10v17H0z"/>
    <path fill="#ff8094" d="M4 4h38v6h11v9h10v8H4z"/>
    <path fill="#ffe2a6" d="M4 4h37v5H4zm55 15h5v5h-5z"/>
    <path fill="#3d306d" d="M8 10h11v8H8zm15 0h11v8H23zm15 0h12v8H38z"/>
    <path fill="#16112d" d="M10 23h12v12H10zm34 0h12v12H44z"/>
    <path fill="#d1beeb" d="M14 27h4v4h-4zm34 0h4v4h-4z"/>
  </g>
</g>
<path fill="#4a3277" d="M0 237h1200v25H0z"/>
<path stroke="#9660a6" stroke-width="3" stroke-dasharray="18 6" d="M0 244h1200M12 254h1200"/>
<path fill="#c6f97d" d="M0 262h1200v4H0z"/>
<use xlink:href="#palm" transform="translate(62 165)"/>
<use xlink:href="#palm" transform="translate(139 198) scale(-.65 .65)"/>
<use xlink:href="#palm" transform="translate(1136 136) scale(-1.3 1.3)"/>
"""

def phase_at(hour):
    if 5 <= hour < 9:
        return "dawn"
    if 9 <= hour < 16:
        return "day"
    if 16 <= hour < 19:
        return "dusk"
    return "night"


def skyline(days, facade, window, distant):
    """One tower per fortnight, oldest at left. Each active day adds one floor."""
    parts = []
    # Use 52 full weeks to keep each of the 26 towers on the same scale.
    for i in range(26):
        fortnight = days[1 + i * 14:1 + (i + 1) * 14]
        floors = sum(level > 0 for _, level in fortnight)
        x = 28 * i
        depth = 21 + (i * 53 % 45)
        parts.append(f'<path fill="{distant}" d="M{x} 153v-{depth}h28v{depth}z"/>')
        top = 142 - 7 * floors
        parts.append(f'<path fill="#261b4c" d="M{x} 153V{top}h25V153z"/>')
        parts.append(f'<path fill="{facade}" d="M{x} 153V{top}h19V153z"/>')
        if floors:
            lights = "".join(f"M{x+3} {top+4+row*7}h5v3h-5z"
                             f"m9 0h4v3h-4z" for row in range(floors))
            parts.append(f'<path fill="{window}" d="{lights}"/>')
            if floors >= 6:
                parts.append(f'<path fill="#261b4c" d="M{x+6} {top}v-5h5v-9h3v9h4v5z"/>')
    return "\n".join(parts)


def sky(phase, day, bands, sun, water, reflection):
    # Weather is an illustration seeded by the local date, not a forecast.
    rainy = day.toordinal() % 11 in (2, 8)
    horizon = 153
    layers = [f'<path fill="{water}" d="M0 0h1200v213H0z"/>']
    for y, color in zip((0, 43, 89, 123), bands):
        layers.append(f'<path fill="{color}" d="M0 {y}h1200V{horizon}H0z"/>')
    if phase in ("night", "dusk"):
        layers.append(STARS)
    sun_y = {"dawn": 94, "day": 56, "dusk": 111, "night": 76}[phase]
    layers.append(f"""
<g transform="translate(848 {sun_y})">
  <path fill="{sun}" d="M-17-44h34v5h10v5h7v7h5v11h5v32h-5v11h-5v7h-7v5h-10v5h-34v-5h-10v-5h-7v-7h-5v-11h-5v-32h5v-11h5v-7h7v-5h10z"/>
  <path fill="{bands[2]}" opacity=".5" d="M-44 11h88v5h-88zm10 14h68v5h-68z"/>
</g>
<path class="breeze" fill="#ffe4dc" opacity=".5" d="M50 66h29V54h12v-8h31v6h13v8h24v6h21v5H50zM491 29h29v-8h18v-6h33v7h16v7h37v5H491zM915 49h27v-6h15v-7h25v6h22v7h34v4H915z"/>
<path fill="{water}" d="M0 153h1200v61H0z"/>
<path fill="{reflection}" d="M812 153h72v5h-72zm-24 9h105v4H788zm32 10h49v4h-49zm-18 9h77v4h-77zm40 10h36v4h-36zm-17 10h31v4h-31z"/>
""")
    for row in range(4):
        ripples = "".join(f"M{x} {161+row*13}h{12 + x%32}v3h-{12+x%32}z"
                          for x in range(-32 + (row * 49) % 100, 1200, 73+row*8))
        motion = "sea" if row % 2 else "foam"
        layers.append(f'<path class="{motion}" fill="{reflection}" opacity=".58" d="{ripples}"/>')
    if rainy:
        layers.append("""
<defs><pattern id="rain" patternUnits="userSpaceOnUse" width="76" height="32">
  <path stroke="#b8edff" stroke-width="2" d="M8 7l-4 11m41-3-4 12"/>
</pattern></defs>
<path fill="#252858" opacity=".34" d="M0 0h1200v211H0z"/>
<path class="showers" fill="url(#rain)" opacity=".5" d="M0-32h1220v254H0z"/>
""")
    return "\n".join(layers)


STARS = """
<g fill="#fff2d2" class="stars">
  <path d="M78 20h5v8h8v5h-8v8h-5v-8h-8v-5h8zM539 41h4v6h6v4h-6v6h-4v-6h-6v-4h6zM1108 72h4v7h7v4h-7v7h-4v-7h-7v-4h7z"/>
  <path d="M35 54h4v4h-4zM214 24h4v4h-4zM314 64h4v4h-4zM470 16h4v4h-4zM634 21h4v4h-4zM753 46h4v4h-4zM937 22h4v4h-4zM1160 36h4v4h-4z"/>
</g>
<path class="meteor" opacity="0" fill="#fff3b9" d="M480 4h5v4h-5zm6-2h8v2h-8zm9-2h9v2h-9z"/>
"""

CAT_BODY = """
    <path fill="#19132c" d="M0 0h15v5h10v5h10v5h30v-5h10V5h10V0h15v25h5v55h-5v5H85v10H65v-5H40v5H20V85H5v-5H0z"/>
    <path fill="#fff1cd" d="M5 5h5v5h10v5h10v5h40v-5h10v-5h10V5h5v25h5v45h-5v5H80v10H70v-5H35v5H25V80H10v-5H5z"/>
    <path fill="#ff859e" d="M10 15h5v5h5v5H10zm70 5h5v-5h5v10H80z"/>
    <path fill="#ffc593" d="M10 70h85v10H10z"/>
    <path fill="#17132b" d="M20 30h65v5h5v30h-5v5H20v-5h-5V35h5z"/>
    <path fill="#ff859e" d="M25 55h10v5H25zm45 0h10v5H70z"/>
"""


def mascot(day, phase):
    if day.month == 6:
        hat = '<path fill="#ffbd64" d="M13 13h18V-6h41v19h19v8H13z"/><path fill="#ef6281" d="M31 5h41v8H31z"/>'
    elif day.month == 10 and day.day >= 25:
        hat = '<path fill="#8353bf" d="M11 12h19V2h9v-17h10v-10h18v9H56v8h9V1h9v11h17v9H11z"/><path fill="#ffb26b" d="M30 5h44v7H30z"/>'
    elif day.month == 12 and day.day <= 25:
        hat = '<path fill="#f35873" d="M24 12V0h6v-10h12v-6h38v8h10V3H76v-6h-8v15z"/><path fill="#fff7df" d="M18 10h63v10H18zM83 0h13v12H83z"/>'
    else:
        hat = ""

    if phase == "night":
        pose = "sleep"
        face = """
<path fill="#c8fb71" d="M30 49h15v5H30zm30 0h15v5H60zm-15 9h10v5H45z"/>
<path class="dream" fill="#fff7e1" d="M109 16h18v5h-6v6h-6v6h12v5h-18V28h6v-6h-6zm20-24h16v8h-5v5h5v5h-16V1h6v-4h-6z"/>
"""
    else:
        pose = "wander"
        face = '<path fill="#c8fb71" d="M30 45h5v-5h5v5h5v5H30zm30 0h5v-5h5v5h5v5H60zM45 55h5v5h5v-5h5v5h-5v5h-5z"/>'
    return f"""
<g transform="translate(205 166)">
  <g class="{pose}">
    <path fill="#231739" d="M5 91h98v6H5z"/>
    <g class="cat">
{CAT_BODY}
{face}
{hat}
    </g>
  </g>
</g>
"""


def render(days, local_now):
    start, end = days[0][0], days[-1][0]
    phase = phase_at(local_now.hour)
    day = local_now.date()
    *bands, sun, distant, facade, window, water, reflection = PALETTES[phase]
    svg = [f"""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1200 488" width="1200" height="488" role="img" shape-rendering="crispEdges">
<title>heyIsaac · {start} — {end} · UTC</title>
<style>{MOTION}</style>
<defs><clipPath id="frame"><rect width="1200" height="488" rx="22"/></clipPath>{TILES}{PALM}</defs>
<g clip-path="url(#frame)">
<rect width="1200" height="488" fill="#1b1535"/>
{sky(phase, day, bands, sun, water, reflection)}
{skyline(days, facade, window, distant)}
{FRONT}
{mascot(day, phase)}
<g id="calendar" transform="translate(0 108)">"""]
    first_row = (start.weekday() + 1) % 7
    for index, (_, intensity) in enumerate(days):
        week, weekday = divmod(first_row + index, 7)
        svg.append(f'<use xlink:href="#t{intensity}" x="{18 + 22*week}" y="{171 + 22*weekday}"/>')
    svg.append(f"""</g>
<text x="20" y="468" fill="#efe4ff" font-family="monospace" font-size="26" shape-rendering="auto">{start} — {end} UTC</text>
<path stroke="#a98edf" stroke-width="3" d="M998 458h16m159 0h16m-8-8v16"/>
""")
    for level in range(5):
        svg.append(f'<use xlink:href="#t{level}" x="{1028 + 28*level}" y="449"/>')
    svg.append("</g></svg>\n")
    result = "\n".join(svg)
    ElementTree.fromstring(result)
    return result


def main():
    now = datetime.now(timezone.utc)
    start = now.date() - timedelta(days=364)
    days = validate(fetch_days(start, now), start)
    result = render(days, now.astimezone(FORTALEZA))
    with NamedTemporaryFile("w", dir=OUTPUT.parent, encoding="utf-8", newline="\n", delete=False) as temp:
        temp.write(result)
    Path(temp.name).replace(OUTPUT)


if __name__ == "__main__":
    main()
