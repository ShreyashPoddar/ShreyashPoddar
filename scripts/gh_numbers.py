"""By-the-numbers card: CGPA + live GitHub activity (data from gh.json, fetched with `gh api graphql`)."""
import json
import os
import datetime as dt
from build_svgs import (svg, text, frame, corners, EASE, LINE, TEXT, MUTED, DIM, AMB, AMB2)

HERE = os.path.dirname(os.path.abspath(__file__))
u = json.load(open(os.environ.get("GH_JSON") or os.path.join(HERE, "gh.json"), encoding="utf-8"))["data"]["user"]
cc = u["contributionsCollection"]
weeks = cc["contributionCalendar"]["weeks"]
days = [d for w in weeks for d in w["contributionDays"]]
total = cc["contributionCalendar"]["totalContributions"]
commits = cc["totalCommitContributions"]
repos = u["repositories"]["totalCount"]

longest = run = 0
for d in days:
    run = run + 1 if d["contributionCount"] else 0
    longest = max(longest, run)
active = sum(1 for d in days if d["contributionCount"])
best = max(days, key=lambda d: d["contributionCount"])


def level(n):
    return 0 if n == 0 else 1 if n <= 3 else 2 if n <= 9 else 3 if n <= 19 else 4


SHADES = ["#16181c", "#3b301b", "#6e5326", "#b08236", AMB2]


def numbers():
    W, H = 1000, 372
    style = f"""
.fill{{transform-box:fill-box;transform-origin:left center;animation:fl 7s {EASE} infinite}}
@keyframes fl{{0%{{transform:scaleX(0)}}45%,85%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}
.cell{{animation:ci .5s ease-out both}}
@keyframes ci{{from{{opacity:0;transform:scale(.3)}}to{{opacity:1;transform:scale(1)}}}}
.cell{{transform-box:fill-box;transform-origin:center}}
.sweep{{animation:sw 6s {EASE} infinite}}
@keyframes sw{{0%{{transform:translateX(0);opacity:0}}10%,90%{{opacity:1}}100%{{transform:translateX(840px);opacity:0}}}}
.hot{{animation:hot 1.8s ease-in-out infinite alternate}}
@keyframes hot{{from{{opacity:.55}}to{{opacity:1}}}}
"""
    b = [frame(W, H, 18)]
    tiles = [("9.92", "CGPA · SRM IST", "10-point scale"),
             (str(total), "contributions", "last 12 months"),
             (str(active), "active days", f"{longest}-day best streak"),
             (str(repos), "public repositories", "plus private & org work")]
    tw = (W - 40) / 4
    for i, (big, lab, small) in enumerate(tiles):
        x = 20 + i * tw
        if i:
            b.append(f'<line x1="{x:.0f}" y1="34" x2="{x:.0f}" y2="138" stroke="{LINE}"/>')
        b.append(text(x + 26, 74, big, 40, AMB2 if i == 0 else TEXT, "s", 600, extra='letter-spacing="-1"'))
        b.append(text(x + 26, 98, lab, 11.5, MUTED, "m"))
        b.append(text(x + 26, 116, small, 10.5, DIM, "m"))
    # CGPA bar under tile 0
    b.append(f'<rect x="46" y="128" width="{tw-52:.0f}" height="4" rx="2" fill="{LINE}"/>')
    b.append(f'<rect class="fill" x="46" y="128" width="{(tw-52)*0.992:.1f}" height="4" rx="2" fill="{AMB}"/>')

    # contribution heatmap
    gx, gy, cs, gap = 96, 222, 12, 4
    step = cs + gap
    b.append(f'<line x1="40" y1="160" x2="{W-40}" y2="160" stroke="{LINE}"/>')
    b.append(text(40, 184, "GITHUB · LAST 12 MONTHS", 10, AMB, "m", 600, extra='letter-spacing="2.5"'))
    b.append(text(W - 40, 184, f"busiest day: {best['contributionCount']} contributions", 10, DIM, "m", anchor="end"))
    for r, lab in [(1, "Mon"), (3, "Wed"), (5, "Fri")]:
        b.append(text(gx - 10, gy + r * step + 10, lab, 9.5, DIM, "m", anchor="end"))
    last_month = None
    cells = []
    for wi, w in enumerate(weeks):
        for d in w["contributionDays"]:
            date = dt.date.fromisoformat(d["date"])
            r = (date.weekday() + 1) % 7  # Sunday first, like GitHub
            n = d["contributionCount"]
            lv = level(n)
            x, y = gx + wi * step, gy + r * step
            delay = 0.2 + wi * 0.018 + r * 0.02
            cls = "cell hot" if lv == 4 else "cell"
            cells.append(f'<rect class="{cls}" style="animation-delay:{delay:.2f}s" x="{x}" y="{y}" width="{cs}" height="{cs}" rx="3" fill="{SHADES[lv]}"/>')
        first = dt.date.fromisoformat(w["contributionDays"][0]["date"])
        if first.month != last_month and first.day <= 7 and wi < len(weeks) - 2:
            b.append(text(gx + wi * step, gy - 8, first.strftime("%b"), 9.5, DIM, "m"))
            last_month = first.month
    b.append("".join(cells))
    b.append(f'<rect class="sweep" x="{gx-6}" y="{gy-4}" width="3" height="{7*step+4}" rx="1.5" fill="{AMB}" opacity=".5"/>')
    # legend
    lx = W - 40 - 5 * step - 70
    b.append(text(lx - 6, H - 18, "less", 9.5, DIM, "m", anchor="end"))
    for k, c in enumerate(SHADES):
        b.append(f'<rect x="{lx + k*step}" y="{H-28}" width="{cs}" height="{cs}" rx="3" fill="{c}"/>')
    b.append(text(lx + 5 * step + 4, H - 18, "more", 9.5, DIM, "m"))
    b.append(corners(W, H, 10, 10))
    return svg("numbers.svg", W, H, "".join(b), style)


if __name__ == "__main__":
    print(numbers(), "bytes", total, commits, repos, longest, active)
