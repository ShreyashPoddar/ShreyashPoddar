"""Custom animated SVGs for the GitHub profile README (site palette: dark + amber)."""
import math
import os
import random

OUT = os.environ.get("ASSETS_DIR") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "profile-repo", "assets")
os.makedirs(OUT, exist_ok=True)

BG, PANEL, LINE = "#0b0c0e", "#101215", "#23262c"
TEXT, MUTED, DIM = "#ece6d8", "#8d877b", "#55524b"
AMB, AMB2, RED = "#d4a24c", "#f2c97a", "#d0583f"
SANS = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'Cascadia Code', Consolas, 'Liberation Mono', monospace"
EASE = "cubic-bezier(.37,0,.63,1)"

BASE = f"""
.s{{font-family:{SANS}}} .m{{font-family:{MONO}}}
.c{{transform-box:fill-box;transform-origin:center}}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}
"""


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(name, w, h, body, style="", defs=""):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
           f'fill="none"><style>{BASE}{style}</style><defs>{defs}</defs>{body}</svg>')
    open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n").write(doc)
    return len(doc)


def text(x, y, s, size=13, color=TEXT, cls="s", weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{color}" font-weight="{weight}" '
            f'text-anchor="{anchor}" {extra}>{esc(s)}</text>')


def frame(w, h, rx=18):
    return (f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="{rx}" fill="{BG}" stroke="{LINE}"/>')


def corners(w, h, pad=14, L=14):
    p = []
    for x, y, dx, dy in [(pad, pad, 1, 1), (w - pad, pad, -1, 1), (pad, h - pad, 1, -1), (w - pad, h - pad, -1, -1)]:
        p.append(f'<path d="M{x} {y+dy*L}V{y}H{x+dx*L}" stroke="{AMB}" stroke-opacity=".55" stroke-width="1.2"/>')
    return "".join(p)


def grains(rnd, n, x0, y0, x1, y1, color=TEXT, rmax=1.1):
    out = []
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        r = rnd.uniform(0.4, rmax)
        d = rnd.uniform(0, 7)
        dur = rnd.uniform(4, 9)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{color}" class="tw" '
                   f'style="animation-duration:{dur:.1f}s;animation-delay:-{d:.1f}s"/>')
    return "".join(out)


GRAIN_CSS = """
.tw{animation:tw 6s ease-in-out infinite alternate}
@keyframes tw{0%{opacity:.08;transform:translateY(0)}100%{opacity:.6;transform:translateY(-6px)}}
"""


# ───────────────────────────── hero ─────────────────────────────
def hero():
    W, H = 1000, 380
    rnd = random.Random(7)
    cx, cy, R = 772, 190, 138
    T = 11.0  # half period, seconds
    style = [GRAIN_CSS, f"""
.d{{animation-timing-function:{EASE},linear;animation-iteration-count:infinite,infinite;animation-direction:alternate,normal}}
@keyframes f{{0%{{opacity:.3}}7%{{opacity:1}}43%{{opacity:1}}57%{{opacity:.14}}93%{{opacity:.14}}100%{{opacity:.3}}}}
.tag{{opacity:0;animation:tag 16s infinite}}
@keyframes tag{{0%{{opacity:0;transform:translateY(8px)}}4%{{opacity:1;transform:translateY(0)}}22%{{opacity:1;transform:translateY(0)}}26%,100%{{opacity:0;transform:translateY(-6px)}}}}
.orb{{animation:spin 26s linear infinite;transform-origin:{cx}px {cy}px}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.scan{{animation:scan 7s {EASE} infinite}}
@keyframes scan{{0%{{transform:translateY(-150px);opacity:0}}15%{{opacity:.5}}85%{{opacity:.5}}100%{{transform:translateY(150px);opacity:0}}}}
.cur{{animation:blink 1.1s steps(1) infinite}}
@keyframes blink{{50%{{opacity:0}}}}
"""]
    body = [frame(W, H, 22),
            f'<circle cx="{cx}" cy="{cy}" r="250" fill="url(#glow)"/>',
            grains(rnd, 150, 20, 20, W - 20, H - 20)]

    # particle sphere: each latitude ring oscillates horizontally (orthographic rotation)
    rings = []
    k = 0
    for lat in range(-81, 82, 9):
        phi = math.radians(lat)
        r = R * math.cos(phi)
        y = cy - R * math.sin(phi)
        n = max(5, int(2 * math.pi * r / 12))
        style.append(f"@keyframes o{k}{{from{{transform:translateX(-{r:.1f}px)}}to{{transform:translateX({r:.1f}px)}}}}")
        for i in range(n):
            th = 2 * math.pi * i / n + rnd.uniform(0, 0.2)
            delay = -(th / math.pi) * T
            amber = rnd.random() < 0.045
            col, rad = (AMB2, 2.4) if amber else (TEXT, 1.35)
            yy = y + rnd.uniform(-3.5, 3.5)
            rings.append(f'<circle class="d" cx="{cx}" cy="{yy:.1f}" r="{rad}" fill="{col}" '
                         f'style="animation-name:o{k},f;animation-duration:{T}s,{2*T}s;animation-delay:{delay:.2f}s,{delay:.2f}s"/>')
        k += 1
    body.append("".join(rings))
    # orbit ring + satellite
    body.append(f'<g class="orb"><ellipse cx="{cx}" cy="{cy}" rx="{R+34}" ry="{(R+34)*0.28:.0f}" '
                f'transform="rotate(-18 {cx} {cy})" stroke="{AMB}" stroke-opacity=".35" stroke-dasharray="2 6"/>'
                f'</g>')
    body.append(f'<circle r="3.2" fill="{AMB2}"><animateMotion dur="9s" repeatCount="indefinite" '
                f'path="M{cx-R-34},{cy} a{R+34},{(R+34)*0.28:.0f} 0 1,0 {2*(R+34)},0 a{R+34},{(R+34)*0.28:.0f} 0 1,0 -{2*(R+34)},0" '
                f'/></circle>'.replace("<circle r", f'<g transform="rotate(-18 {cx} {cy})"><circle r') + "</g>")
    body.append(f'<rect class="scan" x="{cx-R-10}" y="{cy}" width="{2*R+20}" height="1.2" fill="url(#scanline)"/>')

    # text
    body.append(text(64, 86, "00 — PORTFOLIO", 12, MUTED, "m", 500, extra='letter-spacing="3"'))
    body.append(f'<rect x="64" y="100" width="34" height="2" fill="{AMB}"/>')
    body.append(text(62, 166, "Shreyash Poddar", 58, TEXT, "s", 600, extra='letter-spacing="-1"'))
    body.append(text(64, 202, "AI security · interpretability · software · quantum", 15, AMB, "m"))
    tags = ["Building AI agents that can be trusted.",
            "Defending models from prompt injection.",
            "From on-device Android AI to quantum backends.",
            "Technical Director @ ECHO SRM · CGPA 9.92"]
    for i, t in enumerate(tags):
        d = 4 * i - 16 if i else 0
        body.append(f'<g class="tag" style="animation-delay:{d}s">'
                    + text(64, 258, "> " + t, 17, "#cfc8b8", "m") + "</g>")
    body.append(f'<rect class="cur" x="64" y="272" width="10" height="2" fill="{AMB}"/>')
    body.append(text(64, 336, "12.82° N · 80.04° E — Chennai, India", 11, DIM, "m", extra='letter-spacing="1"'))
    body.append(text(W - 64, 336, "shreyashpoddar.pages.dev ↗", 11, MUTED, "m", anchor="end", extra='letter-spacing="1"'))
    body.append(corners(W, H, 18))
    defs = (f'<radialGradient id="glow"><stop offset="0" stop-color="{AMB}" stop-opacity=".16"/>'
            f'<stop offset="1" stop-color="{AMB}" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="scanline"><stop offset="0" stop-color="{AMB}" stop-opacity="0"/>'
            f'<stop offset=".5" stop-color="{AMB2}"/><stop offset="1" stop-color="{AMB}" stop-opacity="0"/></linearGradient>')
    return svg("hero.svg", W, H, "".join(body), "".join(style), defs)


# ───────────────────────────── chapter banners ─────────────────────────────
def chapter(n, title, sub):
    W, H = 1000, 92
    style = f"""
.pulse{{animation:pl 6s {EASE} infinite}}
@keyframes pl{{0%{{transform:translateX(0);opacity:0}}10%{{opacity:1}}90%{{opacity:1}}100%{{transform:translateX(760px);opacity:0}}}}
.n{{animation:nb 4s ease-in-out infinite alternate}}
@keyframes nb{{from{{stroke-opacity:.45}}to{{stroke-opacity:1}}}}
"""
    body = [frame(W, H, 14),
            f'<text x="30" y="64" class="s n" font-size="52" font-weight="300" fill="none" stroke="{AMB}" stroke-width="1">{n:02d}</text>',
            text(118, 44, title, 24, TEXT, "s", 600),
            text(118, 68, sub.upper(), 11, MUTED, "m", extra='letter-spacing="2.5"'),
            f'<line x1="430" y1="46" x2="970" y2="46" stroke="{LINE}"/>',
            f'<rect class="pulse" x="210" y="45" width="60" height="2" rx="1" fill="url(#pg)"/>',
            f'<circle cx="970" cy="46" r="3" fill="{AMB}"/>']
    defs = (f'<linearGradient id="pg"><stop offset="0" stop-color="{AMB}" stop-opacity="0"/>'
            f'<stop offset="1" stop-color="{AMB2}"/></linearGradient>')
    return svg(f"ch{n:02d}.svg", W, H, "".join(body), style, defs)


# ───────────────────────────── numbers ─────────────────────────────
def numbers():
    W, H = 1000, 350
    rnd = random.Random(3)
    style = f"""
.fill{{animation:fl 7s {EASE} infinite}}
@keyframes fl{{0%{{transform:scaleX(0)}}45%,85%{{transform:scaleX(1)}}100%{{transform:scaleX(0)}}}}
.fill{{transform-box:fill-box;transform-origin:left center}}
.q{{animation:q 1.6s steps(1) infinite}}
@keyframes q{{0%{{fill:{AMB2};opacity:1}}50%{{fill:{DIM};opacity:.6}}}}
.st{{animation:st 5s ease-in-out infinite}}
.pod{{animation:pod 2s ease-in-out infinite alternate}}
@keyframes pod{{from{{opacity:.55}}to{{opacity:1}}}}
.rd{{animation:rd 2.4s ease-in-out infinite alternate}}
@keyframes rd{{from{{fill:#1d2025}}to{{fill:#3a3527}}}}
@keyframes st{{0%,100%{{opacity:.15}}40%,60%{{opacity:1}}}}
"""
    body = [frame(W, H, 18)]
    tiles = [("9.92", "CGPA · SRM IST", "10-point scale"),
             ("0.88", "F1 · unseen email injections", "vs 0.57 baseline"),
             ("450K+", "shots on IBM quantum hardware", "real devices"),
             ("1000s", "students on SEPS 2.0", "at the same time")]
    tw = (W - 40) / 4
    for i, (big, lab, small) in enumerate(tiles):
        x = 20 + i * tw
        if i:
            body.append(f'<line x1="{x:.0f}" y1="34" x2="{x:.0f}" y2="{H-34}" stroke="{LINE}"/>')
        body.append(text(x + 26, 74, big, 40, TEXT, "s", 600, extra='letter-spacing="-1"'))
        body.append(text(x + 26, 98, lab, 11.5, MUTED, "m"))
        body.append(text(x + 26, 116, small, 10.5, DIM, "m"))
        vx, vy, vw = x + 26, 140, tw - 52
        if i == 0:
            body.append(f'<rect x="{vx}" y="{vy}" width="{vw}" height="4" rx="2" fill="{LINE}"/>')
            body.append(f'<rect class="fill" x="{vx}" y="{vy}" width="{vw*0.992:.1f}" height="4" rx="2" fill="{AMB}"/>')
        elif i == 1:
            for j, (v, c, nm) in enumerate([(0.88, AMB, "ours"), (0.57, DIM, "base")]):
                yy = vy - 6 + j * 12
                body.append(f'<rect x="{vx}" y="{yy}" width="{vw-40}" height="4" rx="2" fill="{LINE}"/>')
                body.append(f'<rect class="fill" style="animation-delay:{j*0.3}s" x="{vx}" y="{yy}" width="{(vw-40)*v:.1f}" height="4" rx="2" fill="{c}"/>')
                body.append(text(vx + vw - 34, yy + 5, nm, 9.5, MUTED, "m"))
        elif i == 2:
            for j in range(20):
                body.append(f'<circle class="q" cx="{vx + 4 + j*(vw-8)/19:.1f}" cy="{vy+2}" r="3" fill="{DIM}" '
                            f'style="animation-delay:-{rnd.uniform(0,1.6):.2f}s;animation-duration:{rnd.uniform(0.8,2.2):.2f}s"/>')
        else:
            cols, rows = 22, 3
            for a in range(cols):
                for b in range(rows):
                    body.append(f'<rect class="st" x="{vx + a*(vw/cols):.1f}" y="{vy - 6 + b*7}" width="3.5" height="3.5" rx="1" '
                                f'fill="{AMB}" style="animation-delay:{a*0.09 + b*0.05:.2f}s"/>')

    # second row
    body.append(f'<line x1="46" y1="175" x2="{W-46}" y2="175" stroke="{LINE}"/>')
    tiles2 = [("10.0", "SGPA in 3 of 4 semesters", "highest in section · ECE"),
              ("#3", "Tech Mesh Grand Prix", "Swap Edition · SRM"),
              ("6", "projects shipped", "AI · Android · web · quantum"),
              ("3", "research tracks", "confidential until published")]
    g = []
    for i, (big, lab, small) in enumerate(tiles2):
        x = 20 + i * tw
        if i:
            g.append(f'<line x1="{x:.0f}" y1="34" x2="{x:.0f}" y2="{190-34}" stroke="{LINE}"/>')
        g.append(text(x + 26, 74, big, 40, TEXT, "s", 600, extra='letter-spacing="-1"'))
        g.append(text(x + 26, 98, lab, 11.5, MUTED, "m"))
        g.append(text(x + 26, 116, small, 10.5, DIM, "m"))
        vx, vy, vw = x + 26, 140, tw - 52
        if i == 0:
            sw = (vw - 18) / 4
            for j in range(4):
                g.append(f'<rect x="{vx + j*(sw+6):.1f}" y="{vy-2}" width="{sw:.1f}" height="8" rx="2" fill="{LINE}"/>')
                if j < 3:
                    g.append(f'<rect class="fill" style="animation-delay:{j*0.35:.2f}s" x="{vx + j*(sw+6):.1f}" y="{vy-2}" width="{sw:.1f}" height="8" rx="2" fill="{AMB}"/>')
        elif i == 1:
            for j, (hh, place) in enumerate([(13, 2), (19, 1), (9, 3)]):
                bx = vx + j * 34
                col = AMB if place == 3 else "#2a2d33"
                g.append(f'<rect class="{"pod" if place == 3 else ""}" x="{bx}" y="{vy+12-hh}" width="28" height="{hh}" rx="3" fill="{col}"/>')
            g.append(text(vx + 110, vy + 11, "3rd place", 10, AMB2, "m", 600))
        elif i == 2:
            for j in range(6):
                g.append(f'<rect class="st" x="{vx + j*22}" y="{vy-4}" width="14" height="14" rx="3" fill="{AMB}" style="animation-delay:{j*0.3:.1f}s"/>')
        else:
            for j, w in enumerate([0.9, 0.65, 0.8]):
                g.append(f'<rect class="rd" x="{vx}" y="{vy-8+j*8}" width="{(vw-20)*w:.1f}" height="5" rx="1.5" fill="#2a2d33" style="animation-delay:{j*0.5:.1f}s"/>')
            g.append(f'<rect x="{vx+vw-12}" y="{vy-6}" width="12" height="10" rx="2" stroke="{AMB}"/><path d="M{vx+vw-9} {vy-6}v-3a3 3 0 0 1 6 0v3" stroke="{AMB}"/>')
    body.append('<g transform="translate(0,160)">' + "".join(g) + "</g>")
    body.append(corners(W, H, 12, 10))
    return svg("numbers.svg", W, H, "".join(body), style)


# ───────────────────────────── project cards ─────────────────────────────
CW, CH, VH = 490, 300, 178


def wrap(s, n):
    words, lines, cur = s.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n:
            lines.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return lines


def card(name, idx, title, tag, desc, stack, viz, style, defs=""):
    body = [frame(CW, CH, 16),
            f'<rect x="1" y="1" width="{CW-2}" height="{VH}" rx="15" fill="url(#grid)"/>',
            f'<line x1="1" y1="{VH}" x2="{CW-1}" y2="{VH}" stroke="{LINE}"/>',
            viz,
            text(CW - 22, 26, f"P/{idx:02d}", 10, DIM, "m", anchor="end", extra='letter-spacing="1.5"'),
            text(22, VH + 34, title, 19, TEXT, "s", 600),
            text(CW - 22, VH + 33, tag.upper(), 9.5, AMB, "m", anchor="end", extra='letter-spacing="1.8"')]
    for j, ln in enumerate(wrap(desc, 66)[:2]):
        body.append(text(22, VH + 58 + j * 18, ln, 12.5, MUTED, "s"))
    body.append(text(22, CH - 16, stack, 10.5, DIM, "m"))
    gdefs = (f'<pattern id="grid" width="22" height="22" patternUnits="userSpaceOnUse">'
             f'<path d="M22 0H0V22" stroke="#15171b" stroke-width="1"/></pattern>'
             f'<linearGradient id="fadev" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{AMB}" stop-opacity="0"/>'
             f'<stop offset=".5" stop-color="{AMB}" stop-opacity=".9"/><stop offset="1" stop-color="{AMB}" stop-opacity="0"/></linearGradient>')
    return svg(name, CW, CH, "".join(body), GRAIN_CSS + style, gdefs + defs)


def card_firewall():
    rnd = random.Random(11)
    style = f"""
.pk{{animation:6s linear infinite}}
.ok{{animation-name:ok}} .bad{{animation-name:bad}}
@keyframes ok{{0%{{transform:translateX(0);opacity:0;fill:#7d786d}}8%{{opacity:1}}48%{{fill:#7d786d}}54%{{fill:{AMB2}}}92%{{opacity:1}}100%{{transform:translateX(420px);opacity:0;fill:{AMB2}}}}}
@keyframes bad{{0%{{transform:translateX(0);opacity:0;fill:#7d786d}}8%{{opacity:1}}44%{{transform:translateX(186px);fill:#7d786d}}50%{{transform:translateX(192px);fill:{RED};opacity:1}}66%{{transform:translateX(192px);opacity:0;fill:{RED}}}100%{{transform:translateX(192px);opacity:0}}}}
.gate{{animation:gate 1.5s ease-in-out infinite alternate}}
@keyframes gate{{from{{opacity:.35}}to{{opacity:1}}}}
.sw{{animation:sw 3s {EASE} infinite alternate}}
@keyframes sw{{from{{transform:translateY(-52px)}}to{{transform:translateY(52px)}}}}
"""
    v = []
    lanes = [52, 74, 96, 118, 140]
    for li, y in enumerate(lanes):
        for k in range(3):
            bad = rnd.random() < 0.33
            w = rnd.choice([22, 28, 34])
            d = -(k * 2 + li * 0.7 + rnd.uniform(0, 0.6))
            v.append(f'<rect class="pk {"bad" if bad else "ok"}" x="22" y="{y-3}" width="{w}" height="6" rx="3" '
                     f'style="animation-delay:{d:.2f}s"/>')
    v.append(f'<rect class="gate" x="236" y="38" width="18" height="116" rx="9" stroke="{AMB}" fill="{AMB}" fill-opacity=".08"/>')
    v.append(f'<rect class="sw" x="238" y="94" width="14" height="4" rx="2" fill="{AMB2}"/>')
    v.append(f'<path d="M245 14l12 4v8c0 7-5 11-12 13-7-2-12-6-12-13v-8z" stroke="{AMB}" fill="{BG}"/>')
    v.append(text(245, 31, "!", 11, AMB, "m", 700, "middle"))
    v.append(text(22, 170, "untrusted text in", 10, DIM, "m"))
    v.append(text(468, 170, "→ agent", 10, DIM, "m", anchor="end"))
    v.append(text(22, 26, "F1 0.88 vs 0.57", 10.5, AMB, "m"))
    return card("p-firewall.svg", 1, "LLM Firewall", "AI security",
                "Catches hidden instructions in emails and web pages before an AI agent acts on them. Tested only on attacks it never saw.",
                "Python · PyTorch · DeBERTa-v3 · Hugging Face", "".join(v), style)


def appear(name, a, b=88):
    return (f"@keyframes {name}{{0%,{a}%{{opacity:0;transform:translateY(6px)}}{a+5}%,{b}%{{opacity:1;transform:translateY(0)}}"
            f"{b+6}%,100%{{opacity:0;transform:translateY(0)}}}}")


def card_paa():
    style = "\n".join([appear("b1", 6), appear("b2", 20), appear("b3", 34), appear("ch", 50),
                       "".join(f".{k}{{animation:{k} 9s ease-out infinite;opacity:0}}" for k in ("b1","b2","b3","ch")),
                       ".wv{animation:wv .9s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:center}",
                       "@keyframes wv{from{transform:scaleY(.25)}to{transform:scaleY(1)}}"])
    v = [f'<rect x="190" y="14" width="112" height="156" rx="18" stroke="#3a3d44" fill="#0e1013"/>',
         f'<rect x="230" y="20" width="32" height="5" rx="2.5" fill="#24272d"/>']
    bubbles = [("b1", 202, 40, 70, False), ("b2", 222, 70, 68, True), ("b3", 202, 100, 74, False)]
    for nm, x, y, w, mine in bubbles:
        fill = "#2a2a22" if mine else "#1b1d22"
        st = AMB if mine else "#2c2f36"
        v.append(f'<g class="{nm}"><rect x="{x}" y="{y}" width="{w}" height="22" rx="9" fill="{fill}" stroke="{st}" stroke-opacity=".6"/>'
                 f'<rect x="{x+8}" y="{y+7}" width="{w-22}" height="3" rx="1.5" fill="#5e5a52"/>'
                 f'<rect x="{x+8}" y="{y+13}" width="{w-36}" height="3" rx="1.5" fill="#46433d"/></g>')
    v.append(f'<g class="ch">'
             f'<path d="M302 112 C 318 112, 318 92, 334 92" stroke="{AMB}" stroke-dasharray="3 4"/>'
             f'<rect x="334" y="74" width="138" height="38" rx="10" fill="#17140d" stroke="{AMB}"/>'
             + text(348, 90, "REMINDER", 8.5, AMB, "m", 600, extra='letter-spacing="1.5"') +
             f'{text(348, 104, "Submit report · Fri", 11.5, TEXT, "s", 600)}'
             f'<circle cx="456" cy="93" r="7" stroke="{AMB}"/><path d="M452.5 93l2.5 2.5 4.5-5" stroke="{AMB}"/></g>')
    for i in range(9):
        h = [10, 22, 34, 18, 40, 26, 14, 30, 12][i]
        v.append(f'<rect class="wv" x="{40+i*12}" y="{92-h/2}" width="5" height="{h}" rx="2.5" fill="{AMB if i%3==1 else "#6d685e"}" '
                 f'style="animation-delay:-{i*0.13:.2f}s"/>')
    v.append(text(40, 134, "wake word · voice", 10, DIM, "m"))
    v.append(text(40, 26, "EN + Hinglish", 10.5, AMB, "m"))
    v.append(f'<rect x="368" y="148" width="104" height="20" rx="10" stroke="#2c2f36"/>')
    v.append(text(420, 162, "on-device · encrypted", 9, MUTED, "m", anchor="middle"))
    return card("p-paa.svg", 2, "PAA", "on-device AI",
                "Private Android assistant that turns WhatsApp and Telegram chats and voice commands into reminders. Nothing leaves the phone.",
                "Kotlin · Jetpack Compose · Room · SQLCipher · Gemma 3n · Vosk", "".join(v), style)


def card_slope():
    rnd = random.Random(5)
    style = f"""
.rp{{animation:rp 3.2s ease-out infinite;transform-box:fill-box;transform-origin:center}}
@keyframes rp{{0%{{transform:scale(.3);opacity:.9}}100%{{transform:scale(3.2);opacity:0}}}}
.hz{{animation:hz 2.4s ease-in-out infinite alternate}}
@keyframes hz{{from{{opacity:.25}}to{{opacity:.9}}}}
.al{{animation:al 1s steps(1) infinite}}
@keyframes al{{50%{{opacity:.2}}}}
.flow{{stroke-dasharray:4 7;animation:fw 1.4s linear infinite}}
@keyframes fw{{to{{stroke-dashoffset:-22}}}}
"""
    v = [f'<ellipse class="hz" cx="300" cy="78" rx="70" ry="40" fill="url(#heat)"/>']
    for i in range(8):
        pts = []
        for xx in range(0, 491, 14):
            y = 160 - i * 16 + 10 * math.sin(xx / 70 + i * 0.6) + (xx / 490) * 18 * math.sin(i)
            y -= 22 * math.exp(-((xx - 300) / 90) ** 2) * (i / 7)
            pts.append(f"{xx},{y:.1f}")
        col = AMB if i in (4, 5) else "#2a2d33"
        v.append(f'<polyline points="{" ".join(pts)}" stroke="{col}" stroke-opacity="{.55 if col == AMB else 1}"/>')
    sensors = [(70, 132), (160, 104), (300, 78), (390, 96), (450, 54)]
    for j, (x, y) in enumerate(sensors):
        hot = j == 2
        c = RED if hot else AMB
        v.append(f'<circle class="rp" cx="{x}" cy="{y}" r="5" stroke="{c}" style="animation-delay:-{j*0.6:.1f}s"/>')
        v.append(f'<circle cx="{x}" cy="{y}" r="3" fill="{c}"/>')
    v.append(f'<path class="flow" d="M300 78 C 320 46, 335 34, 352 30" stroke="{RED}" stroke-opacity=".8"/>')
    v.append(f'<g class="al"><path d="M300 52l9 16h-18z" fill="{BG}" stroke="{RED}"/></g>')
    v.append(f'<rect x="352" y="16" width="80" height="26" rx="8" fill="#170f0d" stroke="{RED}" stroke-opacity=".7"/>')
    v.append(text(392, 33, "ALERT", 9.5, RED, "m", 700, "middle", 'letter-spacing="2"'))
    v.append(text(22, 26, "AI check → human confirm → alert", 10.5, AMB, "m"))
    defs = (f'<radialGradient id="heat"><stop offset="0" stop-color="{RED}" stop-opacity=".45"/>'
            f'<stop offset="1" stop-color="{RED}" stop-opacity="0"/></radialGradient>')
    return card("p-slope.svg", 3, "SafeSlope-NER", "disaster response",
                "Landslide early warning: field sensors, an ML risk score for every slope, a live map and incident reports over WhatsApp.",
                "Python · FastAPI · React · PostGIS · Redis · Docker · Twilio", "".join(v), style, defs)


def card_aura():
    stages = ["intake", "evaluate", "verify", "interview", "insights"]
    xs = [56 + i * 94 for i in range(5)]
    T = 7.5
    style = [f".tok{{animation:tok {T}s {EASE} infinite}}"]
    kf = []
    for i, x in enumerate(xs):
        a = i * 18
        kf.append(f"{a}%,{a+8}%{{transform:translateX({x-xs[0]}px)}}")
    kf.append(f"100%{{transform:translateX({xs[-1]-xs[0]}px)}}")
    style.append("@keyframes tok{" + "".join(kf) + "}")
    for i in range(5):
        a = i * 18
        style.append(f"@keyframes s{i}{{0%,{max(a-1,0)}%{{stroke:#2e3138}}{a+2}%,94%{{stroke:{AMB}}}100%{{stroke:#2e3138}}}}")
        style.append(f".s{i}{{animation:s{i} {T}s linear infinite}}")
    style.append(".doc{animation:doc 2.5s ease-in infinite}@keyframes doc{0%{transform:translateY(-34px);opacity:0}30%{opacity:1}100%{transform:translate(0,0);opacity:0}}")
    v = [f'<line x1="{xs[0]}" y1="92" x2="{xs[-1]}" y2="92" stroke="#2a2d33" stroke-dasharray="3 5"/>']
    icons = ["▤", "✦", "✓", "◉", "▲"]
    for i, x in enumerate(xs):
        v.append(f'<circle class="s{i}" cx="{x}" cy="92" r="19" fill="{BG}" stroke="#2e3138" stroke-width="1.5"/>')
        v.append(text(x, 97, icons[i], 13, MUTED, "s", anchor="middle"))
        v.append(text(x, 132, stages[i], 10, MUTED, "m", anchor="middle"))
    v.append(f'<circle class="tok" cx="{xs[0]}" cy="92" r="5" fill="{AMB2}"/>')
    for j in range(3):
        v.append(f'<rect class="doc" x="{xs[0]-6}" y="{58}" width="12" height="15" rx="2" stroke="{MUTED}" '
                 f'style="animation-delay:-{j*0.8:.1f}s"/>')
    v.append(text(22, 26, "agentic hiring pipeline", 10.5, AMB, "m"))
    return card("p-aura.svg", 4, "AuraHR", "NeevCloud internship",
                "Agentic AI recruitment platform: resume intake, LLM evaluation, technical verification, interviews and hiring analytics.",
                "Python · LLM agents · React · PostgreSQL · Docker", "".join(v), "\n".join(style))


def card_seps():
    rnd = random.Random(9)
    T = 8
    L = [(70, 34 + i * 20) for i in range(7)]
    M = [(245, 52 + i * 28) for i in range(4)]
    Rr = [(420, 40 + i * 26) for i in range(5)]
    style = [f".ln{{stroke-dasharray:1;stroke-dashoffset:1;animation:dr {T}s {EASE} infinite}}",
             f"@keyframes dr{{0%{{stroke-dashoffset:1;opacity:1}}30%,80%{{stroke-dashoffset:0;opacity:1}}95%,100%{{stroke-dashoffset:0;opacity:0}}}}",
             ".nd{animation:nd 2.6s ease-in-out infinite alternate}@keyframes nd{from{opacity:.45}to{opacity:1}}"]
    v = []
    for i, (x, y) in enumerate(L):
        m = M[rnd.randrange(4)]
        p = Rr[rnd.randrange(5)]
        d = i * 0.35
        v.append(f'<path class="ln" pathLength="1" d="M{x} {y} C {x+80} {y}, {m[0]-80} {m[1]}, {m[0]} {m[1]}" stroke="{AMB}" stroke-opacity=".55" style="animation-delay:{d:.2f}s"/>')
        v.append(f'<path class="ln" pathLength="1" d="M{m[0]} {m[1]} C {m[0]+80} {m[1]}, {p[0]-80} {p[1]}, {p[0]} {p[1]}" stroke="{AMB2}" stroke-opacity=".7" style="animation-delay:{d+0.9:.2f}s"/>')
    for x, y in L:
        v.append(f'<circle class="nd" cx="{x}" cy="{y}" r="4" fill="{TEXT}" style="animation-delay:-{rnd.uniform(0,2):.1f}s"/>')
    for x, y in M:
        v.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{BG}" stroke="{AMB}"/>')
    for x, y in Rr:
        v.append(f'<rect x="{x-6}" y="{y-6}" width="12" height="12" rx="3" fill="{BG}" stroke="{TEXT}" stroke-opacity=".7"/>')
    v.append(text(70, 176, "students", 10, DIM, "m", anchor="middle"))
    v.append(text(245, 176, "guides", 10, DIM, "m", anchor="middle"))
    v.append(text(420, 176, "projects", 10, DIM, "m", anchor="middle"))
    v.append(text(22, 20, "official SRM capstone portal", 10.5, AMB, "m"))
    return card("p-seps.svg", 5, "SEPS 2.0", "ECHO SRM",
                "Fair, transparent capstone allocation for SRM: thousands of students matched with projects and guides.",
                "React 19 · Node.js · Express · Prisma · Docker", "".join(v), "\n".join(style))


def card_quantum():
    rnd = random.Random(2)
    cx, cy, r = 112, 94, 62
    n = 36
    xs, ys = [], []
    for i in range(n + 1):
        t = 2 * math.pi * i / n
        xs.append(f"{cx + 0.78*r*math.cos(t):.1f}")
        ys.append(f"{cy - 0.55*r + 0.2*r*math.sin(t):.1f}")
    style = f"""
.pq{{animation:pq 3s linear infinite}}
@keyframes pq{{0%{{transform:translateX(0);opacity:0}}10%{{opacity:1}}85%{{opacity:1}}100%{{transform:translateX(190px);opacity:0}}}}
.b0{{animation:b0 1.4s steps(1) infinite}} .b1{{animation:b0 1.4s steps(1) infinite reverse}}
@keyframes b0{{0%{{opacity:1}}50%{{opacity:0}}}}
"""
    v = [f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="#2e3138"/>',
         f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*0.28:.1f}" stroke="#2e3138"/>',
         f'<ellipse cx="{cx}" cy="{cy}" rx="{r*0.28:.1f}" ry="{r}" stroke="#23262c" stroke-dasharray="2 4"/>',
         f'<ellipse cx="{cx}" cy="{cy - 0.55*r:.1f}" rx="{0.78*r:.1f}" ry="{0.2*r:.1f}" stroke="{AMB}" stroke-opacity=".3" stroke-dasharray="2 3"/>',
         f'<line x1="{cx}" y1="{cy}" x2="{xs[0]}" y2="{ys[0]}" stroke="{AMB2}" stroke-width="2">'
         f'<animate attributeName="x2" dur="5s" repeatCount="indefinite" values="{";".join(xs)}"/>'
         f'<animate attributeName="y2" dur="5s" repeatCount="indefinite" values="{";".join(ys)}"/></line>',
         f'<circle r="4.5" fill="{AMB2}" cx="{xs[0]}" cy="{ys[0]}">'
         f'<animate attributeName="cx" dur="5s" repeatCount="indefinite" values="{";".join(xs)}"/>'
         f'<animate attributeName="cy" dur="5s" repeatCount="indefinite" values="{";".join(ys)}"/></circle>',
         f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="{TEXT}"/>',
         text(cx, cy - r - 8, "|0⟩", 11, MUTED, "m", anchor="middle"),
         text(cx, cy + r + 16, "|1⟩", 11, MUTED, "m", anchor="middle")]
    wires = [62, 94, 126]
    x0, x1 = 232, 450
    for y in wires:
        v.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#2e3138"/>')
    v.append(f'<rect x="254" y="{wires[0]-11}" width="22" height="22" rx="4" fill="{BG}" stroke="{AMB}"/>' + text(265, wires[0] + 4, "H", 12, AMB, "m", 600, "middle"))
    v.append(f'<line x1="310" y1="{wires[0]}" x2="310" y2="{wires[1]+8}" stroke="{TEXT}" stroke-opacity=".7"/><circle cx="310" cy="{wires[0]}" r="3.5" fill="{TEXT}"/>'
             f'<circle cx="310" cy="{wires[1]}" r="8" fill="{BG}" stroke="{TEXT}" stroke-opacity=".8"/><path d="M302 {wires[1]}h16M310 {wires[1]-8}v16" stroke="{TEXT}" stroke-opacity=".8"/>')
    v.append(f'<rect x="336" y="{wires[2]-11}" width="30" height="22" rx="4" fill="{BG}" stroke="{AMB}"/>' + text(351, wires[2] + 4, "Rz", 11, AMB, "m", 600, "middle"))
    v.append(f'<line x1="388" y1="{wires[1]}" x2="388" y2="{wires[2]+8}" stroke="{TEXT}" stroke-opacity=".7"/><circle cx="388" cy="{wires[1]}" r="3.5" fill="{TEXT}"/>'
             f'<circle cx="388" cy="{wires[2]}" r="8" fill="{BG}" stroke="{TEXT}" stroke-opacity=".8"/><path d="M380 {wires[2]}h16M388 {wires[2]-8}v16" stroke="{TEXT}" stroke-opacity=".8"/>')
    for k, y in enumerate(wires):
        v.append(f'<circle class="pq" cx="{x0+4}" cy="{y}" r="2.6" fill="{AMB2}" style="animation-delay:-{k*0.7+rnd.uniform(0,0.5):.2f}s"/>')
        v.append(f'<rect x="{x1}" y="{y-10}" width="20" height="20" rx="4" fill="{BG}" stroke="#3a3d44"/>')
        d = f"animation-delay:-{rnd.uniform(0,1.4):.2f}s"
        v.append(f'<g class="b0" style="{d}">{text(x1+10, y+4, "0", 11, TEXT, "m", 600, "middle")}</g>')
        v.append(f'<g class="b1" style="{d}">{text(x1+10, y+4, "1", 11, AMB2, "m", 600, "middle")}</g>')
    v.append(text(468, 172, "simulator + real IBM hardware", 10, DIM, "m", anchor="end"))
    return card("p-quantum.svg", 6, "Quantum", "circuits · backends",
                "Browser-based circuit simulator, plus research on running backend security checks as quantum circuits on real IBM hardware.",
                "Qiskit · PennyLane · IBM Quantum · JavaScript", "".join(v), style)


# ───────────────────────────── research (redacted) ─────────────────────────────
def research():
    W, H = 1000, 308
    rnd = random.Random(4)
    style = f"""
.sh{{animation:sh 3.6s {EASE} infinite}}
@keyframes sh{{0%{{transform:translateX(-200px)}}100%{{transform:translateX(1000px)}}}}
.stamp{{animation:stp 5s ease-in-out infinite}}
@keyframes stp{{0%,100%{{opacity:.55}}50%{{opacity:1}}}}
.lk{{animation:lk 2s ease-in-out infinite alternate}}
@keyframes lk{{from{{opacity:.5}}to{{opacity:1}}}}
"""
    rows = [("ANRF-funded ML research project", "government-funded research grant · details under wraps"),
            ("Safety-by-design language model", "multi-token prediction · safety trained in from the start"),
            ("Explainable AI for loan approval", "does explaining a decision change accuracy and fairness?"),
            ("Quantum-native backend security", "security checks as quantum circuits · real IBM hardware")]
    body = [frame(W, H, 18),
            text(40, 50, "CONFIDENTIAL RESEARCH", 12, AMB, "m", 600, extra='letter-spacing="3"'),
            text(40, 72, "Details stay private until publication.", 12, MUTED, "s")]
    body.append(f'<g class="lk"><rect x="{W-74}" y="34" width="30" height="24" rx="5" stroke="{AMB}"/>'
                f'<path d="M{W-67} 34v-6a8 8 0 0 1 16 0v6" stroke="{AMB}"/><circle cx="{W-59}" cy="46" r="2.5" fill="{AMB}"/></g>')
    bars = []
    for i, (t, sub) in enumerate(rows):
        y = 110 + i * 48
        body.append(f'<line x1="40" y1="{y-24}" x2="{W-40}" y2="{y-24}" stroke="{LINE}"/>')
        body.append(text(40, y, f"R/{i+1:02d}", 11, DIM, "m"))
        body.append(text(100, y, t, 17, TEXT, "s", 600))
        body.append(text(100, y + 17, sub, 11, MUTED, "m"))
        x = 560
        while x < W - 60:
            w = rnd.choice([40, 64, 90, 120, 52])
            w = min(w, W - 60 - x)
            if w > 18:
                bars.append(f'<rect x="{x}" y="{y-14}" width="{w}" height="14" rx="2"/>')
                if rnd.random() < .6:
                    bars.append(f'<rect x="{x}" y="{y+4}" width="{max(w*rnd.uniform(.4,.9),14):.0f}" height="9" rx="2"/>')
            x += w + 8
    allbars = "".join(bars)
    body.append(f'<g fill="#1a1c21">{allbars}</g>')
    body.append(f'<g clip-path="url(#bc)"><rect class="sh" x="0" y="80" width="160" height="160" fill="url(#shine)"/></g>')
    body.append(f'<g class="stamp" transform="rotate(-6 790 262)"><rect x="656" y="246" width="268" height="30" rx="4" stroke="{AMB}" stroke-width="1.5"/>'
                + text(790, 266, "UNDER REVIEW · NO PEEKING", 12, AMB, "m", 700, "middle", 'letter-spacing="2.5"') + "</g>")
    body.append(corners(W, H, 12, 10))
    defs = (f'<clipPath id="bc">{allbars}</clipPath>'
            f'<linearGradient id="shine"><stop offset="0" stop-color="{AMB}" stop-opacity="0"/>'
            f'<stop offset=".5" stop-color="{AMB}" stop-opacity=".35"/><stop offset="1" stop-color="{AMB}" stop-opacity="0"/></linearGradient>')
    return svg("research.svg", W, H, "".join(body), style, defs)


# ───────────────────────────── footer ─────────────────────────────
def footer():
    W, H = 1000, 170
    style = [f".w{{animation:wv 3.2s {EASE} infinite alternate}}",
             "@keyframes wv{from{transform:translateY(-14px)}to{transform:translateY(14px)}}"]
    body = [frame(W, H, 18)]
    dots = []
    n = 120
    for i in range(n):
        x = 30 + i * (W - 60) / (n - 1)
        edge = min(i, n - 1 - i) / 20
        op = min(1, edge) * 0.9
        for j, (c, rr) in enumerate([(AMB2, 1.8), (TEXT, 1.1)]):
            delay = -(i * 0.09 + j * 0.8)
            dots.append(f'<circle class="w" cx="{x:.1f}" cy="{62 + j*8}" r="{rr}" fill="{c}" opacity="{op*(1 if j==0 else .5):.2f}" '
                        f'style="animation-delay:{delay:.2f}s"/>')
    body.append("".join(dots))
    body.append(text(W / 2, 122, "Always shipping. Always reading the docs first.", 16, TEXT, "s", 500, "middle"))
    body.append(text(W / 2, 146, "shreyashpoddar.pages.dev", 11, AMB, "m", anchor="middle", extra='letter-spacing="2"'))
    return svg("footer.svg", W, H, "".join(body), "\n".join(style))


if __name__ == "__main__":
    sizes = {"hero": hero(), "research": research(), "footer": footer()}
    for f in (card_firewall, card_paa, card_slope, card_aura, card_seps, card_quantum):
        sizes[f.__name__] = f()
    chapters = [(1, "About", "who I am"), (2, "By the numbers", "signal, not stats"),
                (3, "Projects", "things I built and shipped"), (4, "Research", "in progress · confidential"),
                (5, "Stack", "tools I reach for"), (6, "Track record", "achievements & experience"),
                (7, "Connect", "say hi")]
    for c in chapters:
        sizes[f"ch{c[0]}"] = chapter(*c)
    for k, s in sizes.items():
        print(f"{k:14s} {s/1024:6.1f} KB")
