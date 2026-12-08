#!/usr/bin/env python3
"""Build the animated README intro (three SVG sections, light and dark).

usage, from the repo root:  python tools/build_intro.py   (python3 on macOS or Linux)

Reads   media/logo/reynolds-railway-logo.png   (pixel-art logo in the header)
        geo/corridor-a.geojson, geo/corridor-b.geojson   (pixel-art corridor map)
Writes  assets/01_intro_{light,dark}.svg, assets/02_corridors_{light,dark}.svg,
        assets/03_my_part_{light,dark}.svg

Needs Python 3 with numpy and Pillow. The SVGs are self-contained: no scripts,
no external files or fonts, images embedded as data URIs, so GitHub can show
them through <img>. Every sentence of prose in them is taken from the CV entry
for this project; labels on the map and chart come from the files in this repo.
"""
import os, io, json, math, base64
from xml.sax.saxutils import escape as E
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")
W, X0 = 920, 12
FS, LH, CW = 16, 24, 9.63          # font size, line height, character width of the monospace face
FULL = 82                          # characters in a full-width line
FOLD_T, SLOW = 1.1, 210.0          # first section fills in FOLD_T seconds, the rest advances at SLOW px/s
FOLD = [330]
MAP_URL = "claude.ai/artifact/L5r66M8fBkwAvu2PuxXq3G"

THEMES = {
    "light": dict(bg="#ffffff", ink="#24292f", key="#8a6d1f", val="#0a3069", gold="#9e7e38", rule="#d0d7de", mut="#57606a", red="#cf222e", lineb="#0969da"),
    "dark":  dict(bg="#0d1117", ink="#c9d1d9", key="#d4b55a", val="#79c0ff", gold="#cfb53b", rule="#30363d", mut="#8b949e", red="#f85149", lineb="#79c0ff"),
}

# ---- wording: the CV entry for this project, unchanged -------------------------------------------
TITLE = "REYNOLDS RAILWAY"
SUBTITLE = "Winston-Salem Streetcar Study"
ROLE = "Senior capstone, team of four  |  Fall 2026"
STUDY = ("For my senior capstone, my team of four is studying the feasibility of a five-station electric streetcar "
         "network linking Wake Forest's campuses, the Innovation Quarter, and healthcare hubs, with the City of "
         "Winston-Salem's Department of Transportation as our primary stakeholder. The project answers a transit "
         "system that only 1.3% of residents currently use.")
BULLETS = [
    "Built the traffic workbook and analyzed six University Parkway segments (4,212 m) with NCDOT counts.",
    "Found the busiest block at V/C 0.69 today, 1.38 with a lane removed, and 0.71 with the 2045 streetcar, so it can share the road.",
    "Proposed a five-way intersection redesign; led outreach and the schedule.",
]
# ---- labels: from geo/*.geojson and the station list in map/index.html -----------------------------
CORRIDORS = [
    ("Corridor A", "University Pkwy, Wake Forest Reynolda Campus to", "the R-Line wye. 3.71 mi as drawn on the corridor map."),
    ("Corridor B", "Reynolds Blvd, Indiana Ave and the NCDOT R-Line, to", "the A + B wye. 4.22 mi as drawn on the corridor map."),
]
STATIONS = [   # name, (lat, lon), on a drawn corridor
    ("Wake Forest Reynolda Campus", (36.1368, -80.2706), True),
    ("The Grounds", (36.12884, -80.26149), True),
    ("Innovation Quarter", (36.10436, -80.23794), True),
    ("Union Station at Winston-Salem State University", (36.09357, -80.22816), False),
    ("Atrium Health Wake Forest Baptist Medical Center", (36.08984, -80.26771), False),
]
VC = [("0.69", 0.69, "today", "mut"), ("1.38", 1.38, "lane removed", "red"), ("0.71", 0.71, "2045 streetcar", "gold")]


def T(yg):
    """Seconds at which the scan line reaches global y."""
    return yg / FOLD[0] * FOLD_T if yg <= FOLD[0] else FOLD_T + (yg - FOLD[0]) / SLOW

def png_uri(im):
    b = io.BytesIO(); im.save(b, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()

def rgb(hexcol):
    return tuple(int(hexcol[i:i + 2], 16) for i in (1, 3, 5))

class Art: pass

def pix_logo(wpx, scale, colors=14, thr=0.35):
    """Low resolution, limited palette copy of the team logo, cut to its own silhouette."""
    im = Image.open(os.path.join(ROOT, "media/logo/reynolds-railway-logo.png")).convert("RGBA")
    a = np.asarray(im).astype(float); col, fg = a[..., :3], a[..., 3] > 60
    ys, xs = np.where(fg); y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    col, fg = col[y0:y1, x0:x1], fg[y0:y1, x0:x1]
    H, Wd = fg.shape; hpx = max(1, int(round(wpx * H / Wd)))
    cov = np.asarray(Image.fromarray((fg * 255).astype(np.uint8)).resize((wpx, hpx), Image.BOX)).astype(float) / 255
    pre = Image.fromarray((col * fg[..., None]).astype(np.uint8)).resize((wpx, hpx), Image.BOX)
    small = (np.asarray(pre).astype(float) / np.maximum(cov, 1e-3)[..., None]).clip(0, 255)
    img = ImageEnhance.Contrast(ImageEnhance.Color(Image.fromarray(small.astype(np.uint8))).enhance(1.15)).enhance(1.08)
    q = img.quantize(colors=colors, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG).convert("RGBA")
    arr = np.asarray(q).copy(); mask = cov >= thr; arr[..., 3] = mask * 255
    A = Art(); A.img = Image.fromarray(arr); A.scale = scale; A.mask = mask; A.rows_n = hpx
    A.w, A.h = wpx * scale, hpx * scale
    return A

def load_line(name):
    g = json.load(open(os.path.join(ROOT, "geo", name)))
    return [(lat, lon) for lon, lat in g["features"][0]["geometry"]["coordinates"]]

def pix_map(t, wpx, scale, pad=5):
    """Both corridors and the five station hubs drawn at low resolution from the repo's own geometry. No basemap."""
    a, b = load_line("corridor-a.geojson"), load_line("corridor-b.geojson")
    pts = a + b + [s[1] for s in STATIONS]
    lat0, lat1 = min(p[0] for p in pts), max(p[0] for p in pts)
    lon0, lon1 = min(p[1] for p in pts), max(p[1] for p in pts)
    kx = math.cos(math.radians((lat0 + lat1) / 2))
    s = (wpx - 2 * pad - 1) / ((lon1 - lon0) * kx)
    hpx = int(round((lat1 - lat0) * s)) + 2 * pad + 1
    P = lambda ll: (pad + (ll[1] - lon0) * kx * s, pad + (lat1 - ll[0]) * s)
    im = Image.new("RGBA", (wpx, hpx), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    R = lambda xy: (int(round(xy[0])), int(round(xy[1])))
    d.line([R(P(p)) for p in b], fill=rgb(t["lineb"]) + (255,), width=1)
    d.line([R(P(p)) for p in a], fill=rgb(t["gold"]) + (255,), width=1)
    marks = []
    for i, (name, ll, on) in enumerate(STATIONS):
        x, y = R(P(ll))
        if on:
            d.rectangle([x - 2, y - 2, x + 2, y + 2], fill=rgb(t["ink"]) + (255,))
            d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=rgb(t["gold"]) + (255,))
        else:
            d.rectangle([x - 2, y - 2, x + 2, y + 2], outline=rgb(t["mut"]) + (255,))
        marks.append((x, y, on))
    A = Art(); A.img = im; A.scale = scale; A.rows_n = hpx; A.w, A.h = wpx * scale, hpx * scale; A.marks = marks
    A.path_a = [((x + 0.5) * scale, (y + 0.5) * scale) for x, y in (P(p) for p in a)]
    return A

def pix_bars(t, scale):
    """Three V/C bars on a pixel grid with the 1.00 line dashed across."""
    bw, gap, left, base, unit = 22, 14, 6, 66, 44.0          # unit = pixels per 1.00 of V/C
    wpx, hpx = left + 3 * bw + 2 * gap + 12, base + 1
    im = Image.new("RGBA", (wpx, hpx), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    tops = []
    for i, (lab, v, cap, colkey) in enumerate(VC):
        x = left + i * (bw + gap); top = int(round(base - v * unit))
        d.rectangle([x, top, x + bw - 1, base - 1], fill=rgb(t[colkey]) + (255,))
        d.rectangle([x, top, x + bw - 1, top + 1], fill=rgb(t["ink"]) + (255,))       # cap line
        tops.append((x + bw / 2, top))
    yl = int(round(base - unit))
    for x in range(0, wpx, 4): d.rectangle([x, yl, x + 1, yl], fill=rgb(t["ink"]) + (255,))
    d.rectangle([0, base, wpx - 1, base], fill=rgb(t["mut"]) + (255,))
    A = Art(); A.img = im; A.scale = scale; A.rows_n = hpx; A.w, A.h = wpx * scale, hpx * scale
    A.tops = tops; A.yline = yl; A.base = base
    return A

class Sec:
    def __init__(s, name, alt): s.name, s.alt = name, alt; s.y = 26; s.el = []; s.xcss = ""
    def add(s, y, frag): s.el.append((y, frag))
    def t(s, x, txt, cls="", anchor=None, y=None, raw=False):
        y = s.y if y is None else y
        a = f' text-anchor="{anchor}"' if anchor else ''
        s.add(y, f'<text class="l {cls}" @D@ x="{x:.1f}" y="{y:.1f}"{a}>{txt if raw else E(txt)}</text>')
    def label(s, txt):
        s.y += 6; wpx = len(txt) * 10.4 + 14
        s.add(s.y, f'<g class="l" @D@><text class="lab" x="{X0}" y="{s.y:.1f}">{E(txt)}</text><line class="rl" x1="{X0 + wpx:.1f}" x2="{W - X0}" y1="{s.y - 4.5:.1f}" y2="{s.y - 4.5:.1f}"/></g>')
        s.y += 36

def place_pix(sec, A, x, top, grow=1.6, mask=True):
    A.x, A.top, A.bottom = x, top, top + A.h; A.ext = []
    if mask:
        for r in range(A.rows_n):
            idx = np.where(A.mask[r])[0]
            A.ext.append((x + idx[0] * A.scale, x + (idx[-1] + 1) * A.scale) if len(idx) else None)
    sec.add(top + 4, f'<image class="px" @P{grow}:{A.rows_n}@ x="{x:.1f}" y="{top:.1f}" width="{A.w}" height="{A.h}" href="{png_uri(A.img)}"/>')

def lim(A, y, x_default, n_default):
    """Characters available on the text line with baseline y, left of art A (the text follows its silhouette)."""
    lo, hi = y - 22, y + 10
    xs = [e for r, e in enumerate(A.ext) if e and A.top + r * A.scale < hi and A.top + (r + 1) * A.scale > lo]
    if not xs: return n_default
    xl = min(e[0] for e in xs) - 20
    return max(18, min(n_default, int((xl - x_default) / CW)))

def flow(sec, A, items, n_full=FULL):
    for kind, text in items:
        words = text.split(); first = True; ind = 2 if kind == "b" else 0
        while words:
            n = lim(A, sec.y, X0, n_full) - ind; line = []
            while words and len(" ".join(line + [words[0]])) <= n: line.append(words.pop(0))
            if not line: line.append(words.pop(0))
            ln = " ".join(line)
            if kind == "p": sec.t(X0, ln)
            elif first: sec.t(X0, f'<tspan class="g b">&gt; </tspan>{E(ln)}', raw=True)
            else: sec.t(X0 + 2 * CW, ln)
            first = False; sec.y += LH
        sec.y += 10 if kind == "p" else 5

def pointer(sec, t, x, wpx, label, url):
    """Boxed pointer line: gold label, the address, and an arrow that nudges right."""
    y = sec.y
    sec.add(y, f'<g class="l" @D@><rect class="ptr" x="{x}" y="{y - 24:.1f}" width="{wpx}" height="62" rx="10"/>'
               f'<text class="yr" x="{x + 16}" y="{y - 2:.1f}">{E(label)}</text>'
               f'<text class="v b" x="{x + 16}" y="{y + 23:.1f}" style="font-size:14.5px">{E(url)}</text>'
               f'<path class="nudge" d="M{x + wpx - 40} {y + 7:.1f}h18m-7-7l7 7l-7 7" fill="none" stroke="{t["gold"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></g>')
    sec.xcss += (f'.ptr{{fill:none;stroke:{t["gold"]};stroke-width:1.8}}'
                 '.nudge{animation:nudge 1.6s ease-in-out infinite}@keyframes nudge{0%,100%{transform:translateX(0)}50%{transform:translateX(6px)}}'
                 '@media (prefers-reduced-motion:reduce){.nudge{animation:none}}')
    sec.y = y + 62

def content(t):
    S = []
    # ---------------- 01 intro: title, pixel logo, the study in one paragraph
    s = Sec("01_intro", f"Reynolds Railway: Winston-Salem Streetcar Study. Senior capstone, team of four, Fall 2026. {STUDY}"); S.append(s)
    A = pix_logo(86, 3)
    place_pix(s, A, W - X0 - A.w - 2, 8, grow=1.4)
    s.y = 56; s.t(X0, TITLE, "name"); s.y += 38
    s.t(X0, SUBTITLE, "org"); s.y += 26
    s.t(X0, ROLE, "v b"); s.y += 38
    flow(s, A, [("p", STUDY)])
    s.y = max(s.y, A.bottom + 16)

    # ---------------- 02 corridors: pixel map from the repo's own geometry, legend, link to the live map
    s = Sec("02_corridors", "The corridors, drawn from the route geometry in this repository. Corridor A: University Pkwy, Wake Forest Reynolda Campus to the R-Line wye, 3.71 mi as drawn on the corridor map. Corridor B: Reynolds Blvd, Indiana Ave and the NCDOT R-Line, to the A + B wye, 4.22 mi as drawn on the corridor map. Station hubs: " + "; ".join(n for n, _, _ in STATIONS) + f". Live corridor map: {MAP_URL}"); S.append(s)
    s.label("THE CORRIDORS")
    M = pix_map(t, 94, 3)
    top = s.y - 20; place_pix(s, M, X0, top, grow=1.8, mask=False)
    for i, (x, y, on) in enumerate(M.marks):
        sx, sy = X0 + (x + 0.5) * M.scale, top + (y + 0.5) * M.scale
        s.t(sx + 13, str(i + 1), "nm", y=sy + 5)
    # a streetcar that rides Corridor A once, after the map has drawn in, and stops at the downtown end (CSS offset-path)
    path = "M" + " L".join(f"{X0 + x:.1f} {top + y:.1f}" for x, y in M.path_a[::2] + [M.path_a[-1]])
    s.car = (top + M.h, path, 8.0, f'<rect x="-4.5" y="-4.5" width="9" height="9" fill="{t["ink"]}" stroke="{t["bg"]}" stroke-width="1.5"/>')
    tx = X0 + M.w + 34
    for (name, l1, l2), colkey in zip(CORRIDORS, ("gold", "lineb")):
        s.add(s.y, f'<g class="l" @D@><rect x="{tx}" y="{s.y - 11:.1f}" width="26" height="6" fill="{t[colkey]}"/><text class="b" x="{tx + 36}" y="{s.y:.1f}">{E(name)}</text></g>'); s.y += LH + 1
        s.t(tx, l1, "mu"); s.y += 21; s.t(tx, l2, "mu"); s.y += 34
    s.t(tx, '<tspan class="g b">## </tspan><tspan class="b">Station hubs</tspan>', raw=True); s.y += LH + 3
    for i, (name, _, on) in enumerate(STATIONS):
        mk = (f'<rect x="{tx + 1}" y="{s.y - 12:.1f}" width="12" height="12" fill="{t["ink"]}"/><rect x="{tx + 4}" y="{s.y - 9:.1f}" width="6" height="6" fill="{t["gold"]}"/>' if on
              else f'<rect x="{tx + 2}" y="{s.y - 11:.1f}" width="10" height="10" fill="none" stroke="{t["mut"]}" stroke-width="2"/>')
        s.add(s.y, f'<g class="l" @D@>{mk}<text class="k" x="{tx + 24}" y="{s.y:.1f}">{i + 1}</text><text x="{tx + 24 + 2 * CW:.1f}" y="{s.y:.1f}" style="font-size:15px">{E(name)}</text></g>'); s.y += LH
    s.y += 8; s.t(tx, "Hollow markers: hubs beyond the two drawn corridors.", "sm"); s.y += 46
    pointer(s, t, tx, W - X0 - tx, "LIVE CORRIDOR MAP (2D, 3D, RIDE-THROUGH)", MAP_URL)
    s.y = max(s.y, top + M.h) + 22

    # ---------------- 03 my part: the three CV bullets beside the V/C bars they describe
    s = Sec("03_my_part", "My part. " + " ".join(BULLETS) + " Chart: volume to capacity on the busiest block, 0.69 today, 1.38 with a lane removed, 0.71 with the 2045 streetcar, against a line at 1.00."); S.append(s)
    s.label("MY PART")
    B = pix_bars(t, 3)
    bx, btop = W - X0 - B.w - 8, s.y + 14
    s.t(bx, "V/C, BUSIEST BLOCK", "yr", y=s.y - 2)
    place_pix(s, B, bx, btop, grow=1.2, mask=False)
    B.ext = [(bx - 6, bx + B.w)] * B.rows_n
    for (lab, v, cap, colkey), (cx, topy) in zip(VC, B.tops):
        s.t(bx + cx * B.scale, lab, "b", anchor="middle", y=btop + topy * B.scale - 8)
        s.t(bx + cx * B.scale, cap, "sm", anchor="middle", y=btop + B.h + 18)
    s.t(bx + B.w + 2, "1.00", "sm", anchor="end", y=btop + B.yline * B.scale - 6)
    B.top = btop - 30; B.bottom = btop + B.h + 30; B.rows_n = int((B.h + 60) / B.scale); B.ext = [(bx - 6, bx + B.w)] * B.rows_n
    flow(s, B, [("b", b) for b in BULLETS])
    s.y = max(s.y, B.bottom) + 10
    s.t(X0, '<tspan class="g b">ben@zechman</tspan><tspan class="mu">:~$ </tspan><tspan class="cur">&#9608;</tspan>', raw=True); s.y += 10
    return S

def render(sec, t, off):
    H = int(sec.y + 8)
    dur = T(off + H) - T(off)
    css = f'''text{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,"Liberation Mono","DejaVu Sans Mono",monospace;white-space:pre;font-size:{FS}px;fill:{t["ink"]}}}
.name{{font-size:40px;font-weight:800;letter-spacing:2px}}.org{{font-size:20px;font-weight:700}}
.lab{{font-size:13px;font-weight:700;letter-spacing:2.5px;fill:{t["gold"]}}}.rl{{stroke:{t["rule"]};stroke-width:1}}
.yr{{font-size:11.5px;font-weight:700;letter-spacing:1.5px;fill:{t["gold"]}}}
.k{{fill:{t["key"]};font-weight:700}}.v{{fill:{t["val"]}}}.g{{fill:{t["gold"]}}}.mu{{fill:{t["mut"]};font-size:14.5px}}.b{{font-weight:700}}
.sm{{font-size:12.5px;fill:{t["mut"]}}}.nm{{font-size:13px;font-weight:800;fill:{t["key"]}}}
.px{{image-rendering:pixelated;animation:grow 1.6s both}}@keyframes grow{{from{{clip-path:inset(100% 0 0 0)}}to{{clip-path:inset(0 0 0 0)}}}}
.l{{animation:in .45s ease-out both}}@keyframes in{{from{{opacity:0}}to{{opacity:1}}}}
.scan{{fill:{t["gold"]};opacity:0;animation:scan {dur:.2f}s linear {T(off):.2f}s 1 both}}
@keyframes scan{{0%{{transform:translateY(0);opacity:.85}}99%{{opacity:.85}}100%{{transform:translateY({H}px);opacity:0}}}}
.cur{{animation:blink 1.1s steps(1) infinite}}@keyframes blink{{50%{{opacity:0}}}}
.car{{offset-distance:100%;offset-rotate:0deg}}@keyframes ride{{0%{{offset-distance:0%;opacity:0}}4%{{opacity:1}}100%{{offset-distance:100%;opacity:1}}}}
@media (prefers-reduced-motion:reduce){{.l,.scan,.cur,.px,.car{{animation:none}}.scan{{opacity:0}}}}
''' + sec.xcss
    body = []
    for y, frag in sorted(sec.el, key=lambda e: e[0]):
        if "@P" in frag:
            a = frag.index("@P"); b = frag.index("@", a + 1); g, n = frag[a + 2:b].split(":")
            frag = frag[:a] + f'style="animation-delay:{T(off + y):.2f}s;animation-duration:{g}s;animation-timing-function:steps({n})"' + frag[b + 1:]
        body.append(frag.replace("@D@", f'style="animation-delay:{T(off + y):.2f}s"'))
    if getattr(sec, "car", None):
        y, path, dur, inner = sec.car
        body.append(f'<g class="car" style="offset-path:path(&quot;{path}&quot;);animation:ride {dur:.1f}s linear {T(off + y) + 1.2:.2f}s 1 both">{inner}</g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{E(sec.alt, {chr(34): "&quot;"})}">\n<style>{css}</style>\n'
            + "\n".join(body) + f'\n<rect class="scan" x="0" y="0" width="{W}" height="2" rx="1"/>\n</svg>'), H

def main():
    os.makedirs(OUT, exist_ok=True)
    meta = []
    for th, t in THEMES.items():
        secs = content(t); FOLD[0] = int(secs[0].y + 8); off = 0
        for sec in secs:
            svg, H = render(sec, t, off)
            assert not any(chr(c) in svg for c in (0x2013, 0x2014, 0x2015))
            p = os.path.join(OUT, f"{sec.name}_{th}.svg"); open(p, "w", encoding="utf-8", newline="").write(svg)
            if th == "light": meta.append({"name": sec.name, "alt": sec.alt, "height": H})
            print(f"{sec.name}_{th}.svg  {H}px  {os.path.getsize(p) / 1024:.0f} KB"); off += H
    print("total", off, "px, scan ends at", round(T(off), 1), "s")
    json.dump(meta, open(os.path.join(OUT, "intro.json"), "w", encoding="utf-8", newline=""), indent=1)

if __name__ == "__main__":
    main()
