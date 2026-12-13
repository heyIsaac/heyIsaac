"""Render the desk in Fortaleza time. Only fixed commands affect the artwork."""

import json
import os
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from string import Template
from urllib.request import Request, urlopen
from xml.etree import ElementTree

from activity import FORTALEZA, phase_at

ART = Path(__file__).resolve().parents[1] / "assets/aizaki"
TOKENS = json.loads((ART / "tokens.json").read_text(encoding="utf-8"))
COMMANDS = {"[Kaki] feed": "feed", "[Kaki] mint": "mint", "[Kaki] berry": "berry"}


def recent_issues():
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        return []
    repo = os.getenv("GITHUB_REPOSITORY", "heyIsaac/heyIsaac")
    request = Request(
        f"https://api.github.com/repos/{repo}/issues?state=all&sort=created&direction=desc&per_page=100",
        headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"},
    )
    with urlopen(request, timeout=20) as response:
        return json.load(response)


def interactions(now, issues):
    votes = {}
    fed = False
    for issue in issues:
        command = COMMANDS.get(issue["title"])
        user = issue.get("user") or {}
        if not command or "pull_request" in issue or user.get("type") != "User":
            continue
        created = datetime.fromisoformat(issue["created_at"].replace("Z", "+00:00"))
        age = now - created
        if age < timedelta(0) or age >= timedelta(days=7):
            continue
        if command == "feed":
            fed |= age < timedelta(days=1)
        else:
            # The endpoint sorts newest first. Count one color per account.
            votes.setdefault(user["id"], command)
    counts = Counter(votes.values())
    case = "classic"
    if counts["mint"] != counts["berry"]:
        case = counts.most_common(1)[0][0]
    return fed, case


def season(day):
    if day.month == 6:
        return "junina"
    if day.month == 10 and day.day >= 25:
        return "halloween"
    if day.month == 12 and day.day <= 25:
        return "natal"
    if (day.month, day.day) == (9, 17):
        # The profile repo was created on 2022-09-18 at 01:16 UTC.
        return "birthday"
    return "plain"


def active_days():
    calendar = ElementTree.parse(ART / "world.svg").find(".//*[@id='calendar']")
    if calendar is None or len(calendar) != 365:
        raise ValueError("The companion requires a complete calendar")
    levels = [tile.attrib["{http://www.w3.org/1999/xlink}href"] for tile in calendar]
    return sum(level != "#t0" for level in levels)


def render(now, issues):
    local = now.astimezone(FORTALEZA)
    fed, case = interactions(now, issues)
    if local.date().toordinal() % 31 == 0:
        case = "gold"
    period = phase_at(local.hour)
    if period == "night":
        mood = "asleep"
    elif fed or local.weekday() >= 5:
        mood = "happy"
    elif local.weekday() == 0:
        mood = "focused"
    else:
        mood = "awake"
    body, edge = TOKENS["cases"][case]
    sky, horizon, sea = TOKENS["window"][period]
    count = active_days()
    gems = "".join(
        f'<use href="#gem" x="{302 + 18*i}" y="8" fill="{TOKENS[color] if count >= goal else "#594074"}"/>'
        for i, (goal, color) in enumerate([(7, "phosphor"), (30, "pink"), (100, "gold")])
    )
    template = Template((ART / "src/desk.svg.in").read_text(encoding="utf-8"))
    svg = template.substitute(
        TOKENS, **TOKENS["motion"], body=body, edge=edge, sky=sky, horizon=horizon,
        sea=sea, period=period, mood=mood, season=season(local),
        snack="fed" if fed else "empty", gems=gems,
    )
    ElementTree.fromstring(svg)
    return svg


if __name__ == "__main__":
    image = render(datetime.now(timezone.utc), recent_issues())
    target = ART / "kaki.svg"
    temp = target.with_suffix(".svg.tmp")
    temp.write_text(image, encoding="utf-8", newline="\n")
    temp.replace(target)
