"""Draws the animated plates at the top of the README, in assets/readme/.

Each plate is one frame of a short film about a single finished government job: warm black, ivory type and one
gold point of light. Motion is SMIL, so it plays inside GitHub's <img> tags. Fonts (Instrument Serif and Inter
Tight, both SIL OFL, in assets/fonts) are subset per plate and embedded, so every machine draws the same type.
Instrument Serif has no rupee sign, so the sign is always set in Inter Tight.

Every number is from reports/02-idea-refinement-research.md or the sample contract on the refined idea page.

    pip install fonttools brotli
    python scripts/readme_plates.py
"""

import base64
import io
import math
import os
import random

from fontTools import subset
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "assets", "fonts")
OUT = os.path.join(ROOT, "assets", "readme")

BG, BG_2, RULE = "#0b0a09", "#141210", "#2a2622"
IVORY, IVORY_2, DIM, FAINT = "#f2eee5", "#cfc8ba", "#8a8478", "#5b564d"
GOLD, GOLD_HI, HELD = "#d4b062", "#ffd84a", "#c96a52"
EASE, OUT_E = "0.42 0 0.58 1", "0.16 1 0.3 1"
W = 1200

SERIF, ITALIC, SANS = "serif", "italic", "sans"
FILES = {SERIF: "InstrumentSerif-Regular.ttf", ITALIC: "InstrumentSerif-Italic.ttf", SANS: "InterTight.ttf"}
FACE = {SERIF: "Arrevia Serif", ITALIC: "Arrevia Serif Italic", SANS: "Arrevia Sans"}
STACK = {SERIF: "'Arrevia Serif', Georgia, serif", ITALIC: "'Arrevia Serif Italic', Georgia, serif",
         SANS: "'Arrevia Sans', 'Helvetica Neue', Arial, sans-serif"}
_ADV = {}


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def advance(font):
    if font not in _ADV:
        f = TTFont(os.path.join(FONTS, FILES[font]))
        cmap, hmtx, upm = f.getBestCmap(), f["hmtx"], f["head"].unitsPerEm
        _ADV[font] = ({cp: hmtx[g][0] for cp, g in cmap.items()}, upm)
    return _ADV[font]


def width(s, size, font=SANS, weight=400):
    adv, upm = advance(font)
    fudge = 1 + max(weight - 400, 0) / 4000
    return sum(adv.get(ord(c), upm * 0.55) for c in s) / upm * size * fudge


def wrap(s, size, max_w, font=SANS, weight=400):
    lines, cur = [], ""
    for word in s.split(" "):
        trial = f"{cur} {word}".strip()
        if cur and width(trial, size, font, weight) > max_w:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + [cur] if cur else lines


def kt(n):
    return ";".join(f"{i / (n - 1):.4f}" for i in range(n))


def anim(attr, values, times, dur, spline=EASE, repeat=True, begin="0s", extra=""):
    """Animate attr through values at keyTimes; one spline for every segment."""
    n = len(values.split(";"))
    rep = 'repeatCount="indefinite"' if repeat else 'fill="freeze"'
    return (f'<animate attributeName="{attr}" values="{values}" keyTimes="{times}" calcMode="spline" '
            f'keySplines="{";".join([spline] * (n - 1))}" dur="{dur}s" begin="{begin}" {rep} {extra}/>')


def fade_in(begin, dur=1.6, spline=OUT_E):
    """Once, on load: for the opening titles, which stay up."""
    return (f'<animate attributeName="opacity" values="0;1" keyTimes="0;1" calcMode="spline" keySplines="{spline}" '
            f'dur="{dur}s" begin="{begin}s" fill="freeze"/>')


class Plate:
    def __init__(self, h, name, title, desc):
        self.h, self.name, self.title, self.desc = h, name, title, desc
        self.used, self.defs, self.body = {}, [], []

    def mark(self, font, s):
        self.used.setdefault(font, set()).update(s)

    def text(self, x, y, s, size, font=SANS, fill=IVORY, weight=400, anchor="start", extra="", inner=""):
        """Plain text. A rupee sign inside serif text is set in the sans face."""
        self.mark(font, s)
        a = [f'x="{x:.1f}"', f'y="{y:.1f}"', f'font-family="{STACK[font]}"', f'font-size="{size:g}"',
             f'fill="{fill}"']
        if weight != 400:
            a.append(f'font-weight="{weight}"')
        if anchor != "start":
            a.append(f'text-anchor="{anchor}"')
        if extra:
            a.append(extra)
        content = esc(s)
        if font != SANS and "₹" in s:
            self.mark(SANS, "₹")
            content = esc(s).replace("₹", f'<tspan font-family="{STACK[SANS]}" font-size="{size * 0.78:g}">₹</tspan>')
        return f'<text {" ".join(a)}>{content}{inner}</text>'

    def para(self, x, y, s, size, max_w, lh, font=SANS, fill=IVORY_2, weight=400, anchor="start"):
        return "".join(self.text(x, y + i * lh, line, size, font, fill, weight, anchor)
                       for i, line in enumerate(wrap(s, size, max_w, font, weight)))

    def add(self, *parts):
        self.body.extend(parts)

    def film(self, vignette=True, grain=True):
        """The room: warm black, a vignette and still grain."""
        self.defs.append(
            '<radialGradient id="vig" cx="50%" cy="45%" r="75%"><stop offset="55%" stop-color="#000" stop-opacity="0"/>'
            '<stop offset="100%" stop-color="#000" stop-opacity="0.62"/></radialGradient>'
            '<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" '
            'baseFrequency="0.9" numOctaves="2" seed="7" stitchTiles="stitch"/><feColorMatrix '
            'values="0 0 0 0 0.95  0 0 0 0 0.9  0 0 0 0 0.8  0 0 0 0.9 -0.32"/></filter>')
        self.add(f'<rect width="{W}" height="{self.h}" fill="{BG}"/>')
        self.after = []
        if grain:
            self.after.append(f'<rect width="{W}" height="{self.h}" filter="url(#grain)" opacity="0.10"/>')
        if vignette:
            self.after.append(f'<rect width="{W}" height="{self.h}" fill="url(#vig)"/>')

    def letterbox(self, bar):
        self.after.append(f'<rect width="{W}" height="{bar}" fill="#000"/>'
                          f'<rect y="{self.h - bar}" width="{W}" height="{bar}" fill="#000"/>')

    def scene(self, n, title):
        self.add(self.text(80, 88, f"Scene {n}", 22, ITALIC, GOLD),
                 self.text(80, 140, title, 46, SERIF, IVORY))

    def write(self):
        css = "".join(
            f"@font-face{{font-family:'{FACE[f]}';src:url(data:font/woff2;base64,{_subset(f, c)}) format('woff2');"
            f"font-weight:{'100 900' if f == SANS else '400'};font-style:normal}}"
            for f, c in sorted(self.used.items()))
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{self.h}" viewBox="0 0 {W} {self.h}" '
               f'role="img" aria-labelledby="t d"><title id="t">{esc(self.title)}</title><desc id="d">'
               f'{esc(self.desc)}</desc><style>{css}</style><defs>{"".join(self.defs)}</defs>'
               f'{"".join(self.body)}{"".join(getattr(self, "after", []))}</svg>')
        path = os.path.join(OUT, f"{self.name}.svg")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(svg)
        print(f"{path}  {len(svg) / 1024:.0f} KB")


def _subset(font, chars):
    opts = subset.Options()
    opts.flavor = "woff2"
    opts.layout_features = ["kern", "liga", "tnum", "pnum"]
    opts.name_IDs = []
    opts.notdef_outline = True
    f = TTFont(os.path.join(FONTS, FILES[font]), recalcTimestamp=False)
    sub = subset.Subsetter(options=opts)
    sub.populate(text="".join(sorted(chars | {" "})))
    sub.subset(f)
    buf = io.BytesIO()
    f.flavor = "woff2"
    f.save(buf)
    return base64.b64encode(buf.getvalue()).decode()


def steps_path(pts, X, Y):
    d, length = f"M{X(pts[0][0]):.1f},{Y(pts[0][1]):.1f}", 0.0
    for (t0, v0), (t1, v1) in zip(pts, pts[1:]):
        d += f"H{X(t1):.1f}V{Y(v1):.1f}"
        length += abs(X(t1) - X(t0)) + abs(Y(v1) - Y(v0))
    return d, length


# ── the plates ───────────────────────────────────────────────────────────────────────────────────────────────

def opening():
    h = 620
    p = Plate(h, "00-opening", "Arrevia",
              "Opening title. The work is finished. The money is still held. A close-out tool for India's "
              "government works contractors. A point of light crosses 30 months after completion: the deposit "
              "falls due at month 12 and is still held at month 30.")
    p.film()
    p.defs.append('<linearGradient id="beam" x1="1" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="#ffe7a8" '
                  'stop-opacity="0.16"/><stop offset="1" stop-color="#ffe7a8" stop-opacity="0"/></linearGradient>'
                  '<radialGradient id="halo"><stop offset="0" stop-color="#ffd84a" stop-opacity="0.85"/>'
                  '<stop offset="0.35" stop-color="#ffd84a" stop-opacity="0.22"/><stop offset="1" '
                  'stop-color="#ffd84a" stop-opacity="0"/></radialGradient>')
    # a projector beam from the top right, with dust drifting in it
    p.add(f'<polygon points="1040,40 1130,40 640,{h} 180,{h}" fill="url(#beam)">'
          + anim("opacity", "0.7;1;0.7", "0;0.5;1", 11) + "</polygon>")
    rnd = random.Random(22)
    for _ in range(34):
        t = rnd.random()
        x = 1085 - t * 660 + rnd.uniform(-120, 120) * (0.3 + t)
        y = 60 + t * (h - 100)
        dx, dy = rnd.uniform(-26, 26), rnd.uniform(-30, 10)
        dur = rnd.uniform(16, 32)
        p.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(0.6, 1.7):.1f}" fill="{IVORY}" '
              f'opacity="{rnd.uniform(0.12, 0.45):.2f}"><animateTransform attributeName="transform" type="translate" '
              f'values="0,0;{dx:.0f},{dy:.0f};0,0" dur="{dur:.0f}s" repeatCount="indefinite"/>'
              + anim("opacity", f"0.05;{rnd.uniform(0.3, 0.6):.2f};0.05", "0;0.5;1", rnd.uniform(6, 12))
              + "</circle>")
    # titles: arrive once and stay
    p.add(f'<g opacity="0">{fade_in(0.3, 2.4)}'
          f'<animateTransform attributeName="transform" type="translate" values="0,14;0,0" calcMode="spline" '
          f'keySplines="{OUT_E}" dur="2.4s" begin="0.3s" fill="freeze"/>'
          + p.text(600, 262, "Arrevia", 136, SERIF, IVORY, anchor="middle") + "</g>")
    p.add(f'<line x1="520" x2="680" y1="296" y2="296" stroke="{GOLD}" stroke-width="1" stroke-dasharray="160" '
          f'stroke-dashoffset="160"><animate attributeName="stroke-dashoffset" values="160;0" calcMode="spline" '
          f'keySplines="{OUT_E}" dur="1.8s" begin="1.2s" fill="freeze"/></line>')
    p.add(f'<g opacity="0">{fade_in(1.7, 2)}'
          + p.text(600, 354, "The work is finished. The money is still held.", 38, ITALIC, IVORY, anchor="middle")
          + "</g>")
    p.add(f'<g opacity="0">{fade_in(2.7, 2)}'
          + p.text(600, 396, "A close-out tool for India's government works contractors", 17, SANS, IVORY_2,
                   anchor="middle") + "</g>")
    # the 30 months after completion, crossed by one point of light
    x0, x1, ty, dur = 170, 1030, 478, 15
    X = lambda m: x0 + m / 30 * (x1 - x0)
    a, b = 0.10, 0.82
    reach = lambda m: a + m / 30 * (b - a)
    p.add(f'<line x1="{x0}" x2="{x1}" y1="{ty}" y2="{ty}" stroke="{RULE}" stroke-width="1"/>')
    for m in range(0, 31, 6):
        p.add(f'<line x1="{X(m):.1f}" x2="{X(m):.1f}" y1="{ty - 4}" y2="{ty + 4}" stroke="{FAINT}"/>',
              p.text(X(m), ty + 26, f"{m}", 12, SANS, FAINT, anchor="middle"))
    p.add(p.text(x1 + 18, ty + 4, "months", 12, SANS, FAINT))
    L = x1 - x0
    p.add(f'<line x1="{x0}" x2="{x1}" y1="{ty}" y2="{ty}" stroke="{GOLD}" stroke-width="1.5" '
          f'stroke-dasharray="{L}" stroke-dashoffset="{L}">'
          + anim("stroke-dashoffset", f"{L};{L};0;0", f"0;{a};{b};1", dur, spline="0.3 0 0.7 1")
          + anim("opacity", "0;1;1;1;0", f"0;{a};{b};0.95;1", dur) + "</line>")
    p.add(f'<g><circle r="26" fill="url(#halo)"/><circle r="3.2" fill="#fff6d6"/>'
          f'<animateTransform attributeName="transform" type="translate" values="{x0},{ty};{x0},{ty};{x1},{ty};'
          f'{x1},{ty}" keyTimes="0;{a};{b};1" calcMode="spline" keySplines="{EASE};0.3 0 0.7 1;{EASE}" '
          f'dur="{dur}s" repeatCount="indefinite"/>'
          + anim("opacity", "0;1;1;1;0", f"0;{a};{b};0.95;1", dur) + "</g>")
    for m, label, col, dy in ((0, "work completed", IVORY_2, -18), (12, "deposit falls due", IVORY_2, -18),
                              (30, "still held", GOLD_HI, -18)):
        r = reach(m)
        anchor = "start" if m == 0 else ("end" if m == 30 else "middle")
        x = X(m) - (6 if m == 0 else 0)
        p.add(f'<g opacity="0">' + p.text(x, ty + dy, label, 15, ITALIC, col, anchor=anchor)
              + anim("opacity", "0;0;1;1;0", f"0;{max(r - 0.01, 0.001):.3f};{r + 0.03:.3f};0.95;1", dur) + "</g>")
    p.letterbox(46)
    p.after.append(p.text(600, h - 17, "Refined idea and research, 22 December 2026 · 143 sources", 12, SANS, FAINT,
                          anchor="middle"))
    p.write()


def held():
    h = 600
    p = Plate(h, "01-money-held", "One 2 crore rupee job. 15 lakh rupees held after it ends.",
              "Money held on one 2 crore rupee CPWD job after completion: 15 lakh at completion, 7 lakh after the "
              "provisional completion certificate, 5 lakh after the completion certificate. If the final bill is "
              "passed on time the 5 lakh deposit comes back at month 12; passed at month 30, it stays held 18 "
              "months longer.")
    p.film()
    p.scene(1, "One ₹2 crore job. ₹15 lakh held after it ends.")
    x0, x1, yb, yt = 116, 1120, 516, 236
    X = lambda t: x0 + t / 36 * (x1 - x0)
    Y = lambda v: yb - v / 16 * (yb - yt)
    for v in (0, 5, 10, 15):
        p.add(f'<line x1="{x0}" x2="{x1}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{RULE}"/>',
              p.text(x0 - 12, Y(v) + 4, f"₹{v} lakh" if v else "₹0", 12, SANS, DIM, anchor="end"))
    for t in range(0, 37, 6):
        p.add(p.text(X(t), yb + 24, f"{t}", 12, SANS, DIM, anchor="middle"))
    p.add(p.text(x1, yb + 50, "months after completion", 12, SANS, DIM, anchor="end"))
    dur = 15
    # the 18 extra months
    p.add(f'<g opacity="0"><rect x="{X(12):.1f}" y="{Y(5):.1f}" width="{X(30) - X(12):.1f}" '
          f'height="{Y(0) - Y(5):.1f}" fill="{GOLD_HI}" opacity="0.13"/>'
          + p.text((X(12) + X(30)) / 2, Y(2.5) - 4, "₹5 lakh deposit", 22, ITALIC, GOLD_HI, anchor="middle")
          + p.text((X(12) + X(30)) / 2, Y(2.5) + 20, "held 18 extra months", 22, ITALIC, GOLD_HI, anchor="middle")
          + anim("opacity", "0;0;1;1;0", "0;0.5;0.6;0.94;1", dur) + "</g>")
    ontime, _ = steps_path([(0, 15), (1, 7), (3, 5), (12, 0), (36, 0)], X, Y)
    late, L = steps_path([(0, 15), (1, 7), (3, 5), (30, 0)], X, Y)
    p.add(f'<path d="{ontime}" fill="none" stroke="{IVORY_2}" stroke-width="1.2" stroke-dasharray="5 6" '
          f'opacity="0">' + anim("opacity", "0;0;0.7;0.7;0", "0;0.3;0.4;0.94;1", dur) + "</path>")
    p.add(f'<g opacity="0">' + p.text(X(12) + 10, Y(0) - 10, "dashed: final bill passed on time", 12, SANS, DIM)
          + anim("opacity", "0;0;1;1;0", "0;0.34;0.44;0.94;1", dur) + "</g>")
    a, b = 0.04, 0.5
    p.add(f'<path id="late" d="{late}" fill="none" stroke="{GOLD}" stroke-width="2.6" stroke-linejoin="round" '
          f'stroke-dasharray="{L:.0f}" stroke-dashoffset="{L:.0f}">'
          + anim("stroke-dashoffset", f"{L:.0f};{L:.0f};0;0", f"0;{a};{b};1", dur, spline="0.45 0 0.4 1")
          + anim("opacity", "1;1;1;0", "0;0.5;0.94;1", dur) + "</path>")
    p.defs.append('<radialGradient id="halo"><stop offset="0" stop-color="#ffd84a" stop-opacity="0.9"/>'
                  '<stop offset="0.35" stop-color="#ffd84a" stop-opacity="0.25"/><stop offset="1" '
                  'stop-color="#ffd84a" stop-opacity="0"/></radialGradient>')
    p.add(f'<g opacity="0"><circle r="24" fill="url(#halo)"/><circle r="3.4" fill="#fff6d6"/>'
          f'<animateMotion dur="{dur}s" repeatCount="indefinite" keyPoints="0;0;1;1" keyTimes="0;{a};{b};1" '
          f'calcMode="spline" keySplines="{EASE};0.45 0 0.4 1;{EASE}"><mpath href="#late"/></animateMotion>'
          + anim("opacity", "0;1;1;1;0", f"0;{a};{b};0.94;1", dur) + "</g>")
    events = ((1, "Guarantee back: 80%, then 20%", "start", 196), (12, "Defect period ends: the deposit is due, "
              "if the final bill is passed", "start", 218), (30, "Final bill passed", "end", 196))
    for t, label, anchor, ly in events:
        p.add(f'<line x1="{X(t):.1f}" x2="{X(t):.1f}" y1="{ly + 8}" y2="{yb}" stroke="{FAINT}" '
              f'stroke-dasharray="2 4"/>', p.text(X(t) + (0 if anchor == "start" else 0), ly, label, 13, SANS,
                                                     IVORY_2, anchor=anchor))
    p.write()


def chain():
    h = 540
    p = Plate(h, "02-the-chain", "Everything waits on one paper.",
              "The close-out chain of a sample contract: work completed 10 March 2023, final bill submitted 2 June "
              "2023, defect period ended 10 March 2024. The final bill has not been passed after 3 years 6 months, "
              "so the 5 lakh rupee security deposit is still held.")
    p.film()
    p.scene(2, "Everything waits on one paper.")
    xs, y, dur = [150, 375, 600, 825, 1050], 290, 13
    names = [("Work completed", "10 Mar 2023"), ("Final bill submitted", "2 Jun 2023"),
             ("Defect period ends", "10 Mar 2024"), ("Final bill passed", "Not passed after 3 years 6 months"),
             ("Security deposit back", "₹5,00,000 still held")]
    a, b = 0.06, 0.52
    reach = lambda i: a + (xs[i] - xs[0]) / (xs[3] - xs[0]) * (b - a)
    p.add(f'<line x1="{xs[0]}" x2="{xs[3]}" y1="{y}" y2="{y}" stroke="{RULE}" stroke-width="1.5"/>',
          f'<line x1="{xs[3]}" x2="{xs[4]}" y1="{y}" y2="{y}" stroke="{RULE}" stroke-width="1.5" '
          f'stroke-dasharray="3 6"/>')
    L = xs[3] - xs[0]
    p.add(f'<line x1="{xs[0]}" x2="{xs[3]}" y1="{y}" y2="{y}" stroke="{GOLD}" stroke-width="2" '
          f'stroke-dasharray="{L}" stroke-dashoffset="{L}">'
          + anim("stroke-dashoffset", f"{L};{L};0;0", f"0;{a};{b};1", dur, spline="0.4 0 0.6 1")
          + anim("opacity", "1;1;1;0", "0;0.5;0.94;1", dur) + "</line>")
    for i, (x, (name, sub)) in enumerate(zip(xs, names)):
        blocked, held_ = i == 3, i == 4
        p.add(f'<circle cx="{x}" cy="{y}" r="8" fill="{BG}" stroke="{FAINT}" stroke-width="1.5"/>')
        if i < 4:
            r = reach(i)
            fill = HELD if blocked else GOLD
            p.add(f'<circle cx="{x}" cy="{y}" r="8" fill="{fill}" opacity="0">'
                  + anim("opacity", "0;0;1;1;0", f"0;{max(r - 0.005, 0.001):.3f};{r + 0.02:.3f};0.94;1", dur)
                  + "</circle>")
        p.add(p.text(x, y + 46, name, 17, SANS, IVORY if i < 4 else DIM, 500, anchor="middle"))
        col = GOLD_HI if blocked else (HELD if held_ else DIM)
        for j, line in enumerate(wrap(sub, 14, 240)):
            p.add(p.text(x, y + 70 + j * 19, line, 14, SANS, col, anchor="middle"))
    # the blocked station keeps calling
    r4 = reach(3)
    p.add(f'<g opacity="0">'
          + "".join(f'<circle cx="{xs[3]}" cy="{y}" r="10" fill="none" stroke="{HELD}" stroke-width="1.5">'
                    f'<animate attributeName="r" values="10;44" dur="2.4s" begin="{d}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="opacity" values="0.8;0" dur="2.4s" begin="{d}s" '
                    f'repeatCount="indefinite"/></circle>' for d in (0, 1.2))
          + anim("opacity", "0;0;1;1;0", f"0;{r4:.3f};{r4 + 0.03:.3f};0.94;1", dur) + "</g>")
    p.defs.append('<radialGradient id="halo"><stop offset="0" stop-color="#ffd84a" stop-opacity="0.9"/>'
                  '<stop offset="0.35" stop-color="#ffd84a" stop-opacity="0.25"/><stop offset="1" '
                  'stop-color="#ffd84a" stop-opacity="0"/></radialGradient>')
    p.add(f'<g opacity="0"><circle r="26" fill="url(#halo)"/><circle r="3.4" fill="#fff6d6"/>'
          f'<animateTransform attributeName="transform" type="translate" values="{xs[0]},{y};{xs[0]},{y};'
          f'{xs[3]},{y};{xs[3]},{y}" keyTimes="0;{a};{b};1" calcMode="spline" keySplines="{EASE};0.4 0 0.6 1;'
          f'{EASE}" dur="{dur}s" repeatCount="indefinite"/>'
          + anim("opacity", "0;1;1;0;0", f"0;{a};{b};{b + 0.04};1", dur) + "</g>")
    p.add(f'<g opacity="0">'
          + p.text(600, 470, "If the final bill is stuck, the deposit is stuck too.", 28, ITALIC, IVORY,
                   anchor="middle")
          + anim("opacity", "0;0;1;1;0", f"0;{b + 0.04:.3f};{b + 0.12:.3f};0.94;1", dur) + "</g>")
    p.add(p.text(1120, 88, "Sample contract EE/CD-II/2021/114, for illustration, not real data", 12, SANS, FAINT,
                 anchor="end"))
    p.write()


def scale():
    h = 580
    p = Plate(h, "03-the-scale", "Government buyers: one case in eight, a third of the money.",
              "MSME Samadhaan: 18,938 crore rupees claimed by small suppliers against government buyers, 34.3% of "
              "the money from 12.8% of the cases. About 26,400 government-side cases where the buyer never "
              "replied. Average claim 58 lakh rupees against a government buyer, about 16 lakh against a private "
              "one.")
    p.film()
    p.scene(3, "Government buyers: one case in eight, a third of the money.")
    dur = 13
    p.add(f'<g opacity="0">' + p.text(80, 290, "₹18,938 crore", 92, SERIF, GOLD_HI)
          + anim("opacity", "0;0;1;1;0", "0;0.04;0.14;0.94;1", dur) + "</g>")
    p.add(p.para(82, 330, "claimed by small suppliers against government buyers on MSME Samadhaan, the "
                          "government's delayed-payment portal", 17, 470, 25))
    bx, bw = 650, 470
    for i, (label, pct, col) in enumerate((("Share of cases", 12.8, IVORY_2), ("Share of money", 34.3, GOLD))):
        y = 226 + i * 104
        w = bw * pct / 100
        s0, s1 = 0.1 + i * 0.08, 0.32 + i * 0.08
        p.add(p.text(bx, y, label, 15, SANS, IVORY_2),
              f'<line x1="{bx}" x2="{bx + bw}" y1="{y + 38.5}" y2="{y + 38.5}" stroke="{RULE}"/>',
              f'<rect x="{bx}" y="{y + 16}" width="0" height="22" fill="{col}">'
              + anim("width", f"0;0;{w:.1f};{w:.1f};0", f"0;{s0:.2f};{s1:.2f};0.94;1", dur, spline=OUT_E)
              + "</rect>",
              f'<g opacity="0">' + p.text(bx + w + 14, y + 36, f"{pct}%", 34, SERIF, col)
              + anim("opacity", "0;0;1;1;0", f"0;{s1 - 0.06:.2f};{s1:.2f};0.94;1", dur) + "</g>")
    for x, fig, line in ((80, "26,400", "government-side cases, roughly, where the buyer never replied, against "
                                        "about 2,100 where it did"),
                         (650, "₹58 lakh", "average claim against a government buyer, against about ₹16 lakh "
                                           "against a private one")):
        p.add(p.text(x, 452, fig, 46, SERIF, IVORY), p.para(x + 2, 484, line, 15, 440, 22, fill=DIM))
    p.add(p.text(80, 556, "MSME Samadhaan live table, read 22 Dec 2026. Published pending totals disagree, from "
                          "₹19,835 to ₹31,039 crore, because \u201cpending\u201d is defined differently.", 12, SANS,
                 FAINT))
    p.write()


def product():
    h = 660
    p = Plate(h, "04-one-row", "One row per contract, and the one paper in the way.",
              "What the first version shows for one sample contract, EE/CD-II/2021/114: nothing due now or later, "
              "5 lakh rupees blocked because the final bill is not passed, and a 2 lakh rupee guarantee to "
              "discharge that costs 5,900 rupees a year. The next action is a request to pass the final bill, "
              "ready to sign on the contractor's own letterhead.")
    p.film()
    p.scene(4, "One row per contract, and the one paper in the way.")
    dur = 15
    cx, cy, cw, ch = 80, 184, 1040, 404
    p.add(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" fill="{BG_2}"/>')
    p.add(p.text(cx + 36, cy + 52, "Work order EE/CD-II/2021/114", 30, SERIF, IVORY),
          p.text(cx + 36, cy + 80, "Road resurfacing · CPWD Civil Division II · contract value ₹2,00,00,000 · "
                                   "GCC 2023 rules", 14, SANS, DIM),
          p.text(cx + cw - 36, cy + 52, "Sample contract, not real data", 13, ITALIC, FAINT, anchor="end"))
    buckets = (("₹0", "Due now", False), ("₹0", "Due later", False),
               ("₹5,00,000", "Blocked by a missing document: final bill not passed", True),
               ("₹2,00,000", "Guarantee to discharge, costing ₹5,900 a year", False))
    colw = (cw - 72) / 4
    for i, (fig, label, hot) in enumerate(buckets):
        x, y = cx + 36 + i * colw, cy + 150
        s0 = 0.05 + i * 0.05
        inner = (p.text(x, y, fig, 40, SERIF, GOLD_HI if hot else IVORY)
                 + p.para(x, y + 30, label, 14, colw - 30, 20, fill=IVORY_2 if hot else DIM))
        if hot:
            inner = (f'<rect x="{x - 14}" y="{y - 50}" width="{colw - 8:.0f}" height="128" fill="{GOLD_HI}" '
                     f'opacity="0">' + anim("opacity", "0;0;0.09;0.09;0", "0;0.3;0.38;0.94;1", dur) + "</rect>"
                     + f'<rect x="{x - 14}" y="{y - 50}" width="2" height="0" fill="{GOLD_HI}">'
                     + anim("height", "0;0;128;128;0", "0;0.3;0.38;0.94;1", dur, spline=OUT_E) + "</rect>" + inner)
        p.add(f'<g opacity="0">' + inner
              + anim("opacity", "0;0;1;1;0", f"0;{s0:.2f};{s0 + 0.08:.2f};0.94;1", dur) + "</g>")
    ny = cy + 300
    p.add(f'<line x1="{cx + 36}" x2="{cx + cw - 230}" y1="{ny - 34}" y2="{ny - 34}" stroke="{RULE}"/>')
    p.add(f'<g opacity="0">' + p.text(cx + 36, ny, "Next action, ready to sign", 15, SANS, IVORY, 600)
          + p.para(cx + 36, ny + 26, "A request to pass the final bill, citing the GCC 2023 final-bill clause and "
                                     "the 5% simple interest owed on undisputed items since 2 Sep 2023. On the "
                                     "contractor's own letterhead, with the completion certificate attached.",
                   15, 760, 22)
          + anim("opacity", "0;0;1;1;0", "0;0.42;0.5;0.94;1", dur) + "</g>")
    # the letter slides up into the frame and is signed
    lx, ly = cx + cw - 190, cy + ch - 168
    lines = "".join(f'<line x1="{lx + 16}" x2="{lx + 16 + w}" y1="{ly + 34 + k * 13}" y2="{ly + 34 + k * 13}" '
                    f'stroke="#b9b1a2" stroke-width="2"/>' for k, w in enumerate((70, 104, 98, 104, 86, 60)))
    sig = (f"M{lx + 18},{ly + 134} c8,-16 14,-18 16,-6 s6,10 12,-4 s8,-12 12,2 s10,6 16,-6 s8,-6 14,2 "
           f"s8,4 14,-2")
    p.defs.append(f'<clipPath id="slot"><rect x="{lx - 10}" y="{cy}" width="200" height="{ch}"/></clipPath>')
    p.add(f'<g clip-path="url(#slot)"><g opacity="0">'
          f'<rect x="{lx}" y="{ly}" width="154" height="170" fill="{IVORY}"/>'
          f'<rect x="{lx + 16}" y="{ly + 14}" width="44" height="6" fill="{GOLD}"/>{lines}'
          f'<path d="{sig}" fill="none" stroke="#1f3a8a" stroke-width="1.6" stroke-linecap="round" '
          f'stroke-dasharray="140" stroke-dashoffset="140">'
          + anim("stroke-dashoffset", "140;140;0;0;140", "0;0.6;0.72;0.94;1", dur) + "</path>"
          f'<animateTransform attributeName="transform" type="translate" values="0,180;0,180;0,0;0,0;0,180" '
          f'keyTimes="0;0.46;0.58;0.94;1" calcMode="spline" keySplines="{EASE};{OUT_E};{EASE};{EASE}" '
          f'dur="{dur}s" repeatCount="indefinite"/>'
          + anim("opacity", "0;0;1;1;0", "0;0.46;0.5;0.94;1", dur) + "</g></g>")
    p.add(p.text(80, h - 34, "Plain code does every calculation in exact decimals. A person checks every number "
                             "against its source page before a contractor sees it.", 13, SANS, DIM))
    p.write()


def credits():
    h = 560
    p = Plate(h, "05-credits", "Flat fees for the paperwork. Never a share of what a department releases.",
              "Closing card. Flat fees for the paperwork, never a share of what a department releases. Credits: the "
              "rules, data and laws read for the research, 143 sources, 22 December 2026.")
    p.film()
    p.add(p.text(600, 150, "Flat fees for the paperwork.", 46, SERIF, IVORY, anchor="middle"),
          p.text(600, 204, "Never a share of what a department releases.", 34, ITALIC, GOLD_HI, anchor="middle"))
    p.add(p.para(600, 246, "A share of released money would look like liaison work under the Prevention of "
                           "Corruption Act. So the audit and each release file have a fixed price, and every "
                           "letter goes out on the contractor's own letterhead.", 15, 720, 22, fill=DIM,
                 anchor="middle"))
    roll = (("Rules read", "CPWD GCC 2023 · GFR 2017 · NHAI EPC · Railways GCC 2022 · GeM"),
            ("Data", "MSME Samadhaan · answers in Parliament · state arrears reports"),
            ("Law checked", "MSMED Act · Prevention of Corruption Act s.7A · Advocates Act"),
            ("", "ICAI fee rules · DPDP Rules 2025"),
            ("Closest competitor", "FundRaksha"),
            ("Research", "143 sources · 22 December 2026"),
            ("Next", "Close-out audits on 10 contractors' finished jobs"),
            ("Built by", "kartikeyajay2006"))
    top, bot, lh = 330, 500, 34
    total = len(roll) * lh + (bot - top)
    dur = 26
    p.defs.append(f'<linearGradient id="fadeg" x1="0" y1="{top}" x2="0" y2="{bot}" gradientUnits="userSpaceOnUse">'
                  f'<stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.25" stop-color="#fff"/>'
                  f'<stop offset="0.75" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>'
                  f'</linearGradient><mask id="fade" maskUnits="userSpaceOnUse" x="0" y="{top}" width="{W}" '
                  f'height="{bot - top}"><rect x="0" y="{top}" width="{W}" height="{bot - top}" fill="url(#fadeg)"/>'
                  f'</mask>')
    rows = "".join(p.text(584, bot + 20 + i * lh, role, 17, ITALIC, DIM, anchor="end")
                   + p.text(608, bot + 20 + i * lh, val, 15, SANS, IVORY_2) for i, (role, val) in enumerate(roll))
    p.add(f'<g mask="url(#fade)"><g>{rows}<animateTransform attributeName="transform" type="translate" '
          f'values="0,0;0,{-total}" dur="{dur}s" repeatCount="indefinite"/></g></g>')
    p.letterbox(40)
    p.after.append(p.text(600, h - 14, "Arrevia", 18, SERIF, DIM, anchor="middle"))
    p.write()


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    opening()
    held()
    chain()
    scale()
    product()
    credits()
