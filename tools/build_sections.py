#!/usr/bin/env python3
"""Build the animated section openers of the README (six SVGs, light and dark).

usage, from the repo root:  python3 tools/build_sections.py

Reads   media/route-options/*.jpg, media/map/map-downtown-candidate-streets-3d.jpg,
        media/map/map-ride-view-phone.png   (pixelated into the openers' artwork)
Writes  assets/s1_routes_*.svg, s2_downtown_*, s3_traffic_*, s4_five_way_*, s5_map_*, s6_deliverables_*

Same look and rules as tools/build_intro.py (it borrows its helpers): monospace text, gold scan
line, pixel-art images embedded as data URIs, no scripts or external files. Every number in the
openers is read from the documents in reports/ and slides/ (named under each opener); the only
sentences about my own work are the CV lines in build_intro.py.
"""
import os, sys
from xml.sax.saxutils import escape as E
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_intro as B
from build_intro import Sec, Art, place_pix, png_uri, rgb, W, X0, CW, LH, THEMES, BULLETS, MAP_URL

ROOT, OUT = B.ROOT, B.OUT


def pix_photo(path, wpx, scale, colors=18, crop=None):
    """Low resolution, limited palette copy of one of the repo's own images."""
    im = Image.open(os.path.join(ROOT, path)).convert("RGB")
    if crop: im = im.crop(crop)
    hpx = max(1, round(wpx * im.height / im.width))
    q = im.resize((wpx, hpx), Image.BOX).quantize(colors=colors, method=Image.MEDIANCUT, dither=Image.NONE).convert("RGBA")
    A = Art(); A.img = q; A.scale = scale; A.rows_n = hpx; A.w, A.h = wpx * scale, hpx * scale
    return A


ROUTE_INK = [(176, 155, 224), (241, 228, 132), (219, 114, 110), (121, 178, 143)]   # line colour on each option map, A to D


def pix_route(path, wpx, scale, t, colkey, ink_rgb):
    """A route option map at low resolution: the drawn route in one colour over a faint two-tone basemap."""
    import numpy as np
    im = Image.open(os.path.join(ROOT, path)).convert("RGB")
    line = np.linalg.norm(np.asarray(im).astype(float) - np.array(ink_rgb, float), axis=2) < 48
    hpx = round(wpx * im.height / im.width)
    cov = np.asarray(Image.fromarray((line * 255).astype(np.uint8)).resize((wpx, hpx), Image.BOX)).astype(float) / 255
    lum = np.asarray(im.convert("L").resize((wpx, hpx), Image.BOX)).astype(float)
    bg, mu, ink = (np.array(rgb(t[k]), float) for k in ("bg", "mut", "ink"))
    lo, hi = bg * 0.86 + mu * 0.14, bg * 0.94 + mu * 0.06
    out = np.where((lum < np.percentile(lum, 12))[..., None], lo, hi)
    out[cov > 0.10] = rgb(t[colkey])
    arr = np.dstack([out, np.full((hpx, wpx), 255.0)]).astype(np.uint8)
    A = Art(); A.img = Image.fromarray(arr); A.scale = scale; A.rows_n = hpx; A.w, A.h = wpx * scale, hpx * scale
    return A


def head(s, num, label, title):
    """Big gold number, small-caps label and a rule, then the section title."""
    wl = len(label) * 10.4
    s.add(s.y, f'<g class="l" @D@><text class="num" x="{X0}" y="{s.y + 14:.1f}">{num}</text>'
               f'<text class="lab" x="{X0 + 66}" y="{s.y + 13:.1f}">{E(label)}</text>'
               f'<line class="rl" x1="{X0 + 80 + wl:.1f}" x2="{W - X0}" y1="{s.y + 8.5:.1f}" y2="{s.y + 8.5:.1f}"/></g>')
    s.y += 52
    s.t(X0, title, "hd"); s.y += 34


def wrap(s, text, n, cls="", x=X0, lh=LH, bullet=False):
    words = text.split(); first = True
    while words:
        line = []
        lim = n - (2 if bullet else 0)
        while words and len(" ".join(line + [words[0]])) <= lim: line.append(words.pop(0))
        if not line: line.append(words.pop(0))
        ln = " ".join(line)
        if bullet and first: s.t(x, f'<tspan class="g b">&gt; </tspan>{E(ln)}', raw=True)
        elif bullet: s.t(x + 2 * CW, ln, cls)
        else: s.t(x, ln, cls)
        first = False; s.y += lh


def hbars(s, t, x, rows, vmax, wmax, chosen, unit=""):
    """Rows of label, pixel bar, value. rows = [(label, value, text)]; the chosen row is gold."""
    lw = max(len(r[0]) for r in rows) * CW + 14
    for lab, v, txt in rows:
        w = int(round(v / vmax * wmax / 3)) * 3
        col = t["gold"] if lab == chosen else t["mut"]
        s.add(s.y, f'<g class="l" @D@><text class="{"b" if lab == chosen else ""}" x="{x}" y="{s.y:.1f}">{E(lab)}</text>'
                   f'<rect x="{x + lw:.1f}" y="{s.y - 13:.1f}" width="{w}" height="12" fill="{col}" class="bar"/>'
                   f'<rect x="{x + lw:.1f}" y="{s.y - 13:.1f}" width="{w}" height="3" fill="{t["ink"]}" opacity=".35"/>'
                   f'<text class="{"g b" if lab == chosen else "mu"}" x="{x + lw + w + 10:.1f}" y="{s.y:.1f}">{E(txt)}</text></g>')
        s.y += 26


def content(t):
    S = []
    # ---------------- s1 routes: the four route concepts, pixelated from the route option maps
    s = Sec("s1_routes", "01 Routes. Four concepts, one carried forward. Each is built on a corridor that already exists. "
            "A, University Pkwy: 3.5 mi, reaches 3 of 3 required hubs, rank total 8, carried forward. "
            "B, Reynolds Blvd and the rail line: 4.3 mi, 2 of 3, out at step 1. C, the loop: 7.9 mi, 3 of 3, rank total 12. "
            "D, Reynolda Road: not measured, 2 of 3, out at step 1. Source: conceptual design document, Figures 1 and 2. "
            "Pixel art of the four route option maps."); S.append(s)
    head(s, "01", "ROUTES", "Four concepts, one carried forward")
    tiles = []
    files = ["option-a-university-parkway", "option-b-reynolds-blvd-rail-corridor", "option-c-the-loop", "option-d-reynolda-road"]
    tx0, ty0, tw = W - X0 - 2 * 126 - 10, 78, 42
    for i, f in enumerate(files):
        A = pix_route(f"media/route-options/{f}.jpg", tw, 3, t, ("gold", "mut", "ink", "mut")[i], ROUTE_INK[i])
        x, y = tx0 + (i % 2) * (A.w + 10), ty0 + (i // 2) * (A.h + 30)
        place_pix(s, A, x, y, grow=1.2, mask=False)
        s.t(x, "ABCD"[i], "k", y=y + A.h + 20)
        tiles.append((x, y, A))
    wrap(s, "Each is built on a corridor that already exists.", 52); s.y += 8
    rows = [("A", "University Pkwy", "3.5 mi", "3 of 3", "rank 8, carried forward", "gold"),
            ("B", "Reynolds Blvd + rail", "4.3 mi", "2 of 3", "out at step 1", "mut"),
            ("C", "The loop, A + B", "7.9 mi", "3 of 3", "rank 12", "ink"),
            ("D", "Reynolda Road", "not measured", "2 of 3", "out at step 1", "mut")]
    s.t(X0 + 3 * CW, "ROUTE", "yr"); s.t(X0 + 25 * CW, "HUBS", "yr"); s.t(X0 + 33 * CW, "RESULT", "yr"); s.y += 24
    for k, name, ln, hubs, res, col in rows:
        s.add(s.y, f'<g class="l" @D@><text class="k" x="{X0}" y="{s.y:.1f}">{k}</text><text x="{X0 + 3 * CW:.1f}" y="{s.y:.1f}">{E(name)}</text>'
                   f'<text class="v" x="{X0 + 25 * CW:.1f}" y="{s.y:.1f}">{hubs}</text>'
                   f'<text class="{"g b" if col == "gold" else "mu"}" x="{X0 + 33 * CW:.1f}" y="{s.y:.1f}">{E(res)}</text></g>')
        s.y += 18; s.t(X0 + 3 * CW, ln, "sm"); s.y += 22
    s.y += 6; s.t(X0, "Rank total, lower is better. Conceptual design document, Figures 1 and 2.", "sm"); s.y += 10
    s.y = max(s.y, ty0 + 2 * (tiles[0][2].h + 30)) + 8

    # ---------------- s2 downtown: cross-street scores beside a pixel copy of the 3D candidate-street view
    s = Sec("s2_downtown", "02 Downtown. Which cross street. Corridor A has to cross downtown from Marshall St to Patterson Ave. "
            "Each block was graded 1 to 3 on six checks and the scores averaged by length. Cherry 2.67, 8th / MLK 2.51, 5th 2.46, "
            "7th 2.46, 4th 2.43, chosen: lands at N Patterson, by the R-Line. Source: Design Review 2, slide 8. "
            "Pixel art of the corridor map's 3D view of the candidate streets."); S.append(s)
    head(s, "02", "DOWNTOWN", "Which cross street")
    A = pix_photo("media/map/map-downtown-candidate-streets-3d.jpg", 100, 3, colors=16)
    place_pix(s, A, W - X0 - A.w, s.y - 30, grow=1.6, mask=False); bot = s.y - 30 + A.h
    wrap(s, "Corridor A has to cross downtown from Marshall St to Patterson Ave. Each block was graded 1 to 3 on six checks, averaged by length.", 54)
    s.y += 12; s.t(X0, "SCORE, OUT OF 3", "yr"); s.y += 26
    hbars(s, t, X0, [("Cherry", 2.67, "2.67"), ("8th / MLK", 2.51, "2.51"), ("5th", 2.46, "2.46"), ("7th", 2.46, "2.46"), ("4th", 2.43, "2.43 chosen")],
          3.0, 330, "4th")
    s.y += 4; wrap(s, "4th lands at N Patterson, by the R-Line. Design Review 2, slide 8.", 60, "sm", lh=19)
    s.y = max(s.y, bot + 16) + 4

    # ---------------- s3 traffic: the five V/C cases as pixel bars, the CV lines beside them
    VC5 = [("0.69", 0.69, "today", "C", "mut"), ("0.95", 0.95, "2045", "D", "mut"), ("1.38", 1.38, "lane", "F", "red"),
           ("0.71", 0.71, "2045 +", "C", "gold"), ("0.91", 0.91, "own", "D", "mut")]
    s = Sec("s3_traffic", "03 Traffic. University Pkwy past The Grounds. " + " ".join(BULLETS[:2]) +
            " Peak flow 23,500 times 0.100 times 0.513 divided by 0.92 is 1,311 veh/h against a capacity of 1,900 veh/h. "
            "Chart, volume to capacity: today 0.69 LOS C; 2045 mixed traffic 0.95 LOS D; one lane given to the streetcar 1.38 LOS F; "
            "2045 with the streetcar sharing the road 0.71 LOS C; 2045 with the streetcar in its own lane 0.91 LOS D. "
            "Sources: Technical Check-In 2 and Design Review 2, slide 7."); S.append(s)
    head(s, "03", "TRAFFIC", "University Pkwy past The Grounds")
    bw, gap, base, unit = 16, 10, 70, 44.0
    wpx = 5 * bw + 4 * gap + 8
    im = Image.new("RGBA", (wpx, base + 1), (0, 0, 0, 0)); d = ImageDraw.Draw(im); tops = []
    for i, (lab, v, cap, los, ck) in enumerate(VC5):
        x = 4 + i * (bw + gap); top = int(round(base - v * unit))
        d.rectangle([x, top, x + bw - 1, base - 1], fill=rgb(t[ck]) + (255,)); d.rectangle([x, top, x + bw - 1, top + 1], fill=rgb(t["ink"]) + (255,))
        tops.append((x + bw / 2, top))
    yl = int(round(base - unit))
    for x in range(0, wpx, 4): d.rectangle([x, yl, x + 1, yl], fill=rgb(t["ink"]) + (255,))
    d.rectangle([0, base, wpx - 1, base], fill=rgb(t["mut"]) + (255,))
    Bc = Art(); Bc.img = im; Bc.scale = 3; Bc.rows_n = base + 1; Bc.w, Bc.h = wpx * 3, (base + 1) * 3
    bx, btop = W - X0 - Bc.w - 4, s.y + 6
    s.t(bx, "V/C, PEAK DIRECTION", "yr", y=s.y - 14)
    place_pix(s, Bc, bx, btop, grow=1.2, mask=False)
    for (lab, v, cap, los, ck), (cx, ty) in zip(VC5, tops):
        s.t(bx + cx * 3, lab, "b", anchor="middle", y=btop + ty * 3 - 22)
        s.t(bx + cx * 3, cap, "sm", anchor="middle", y=btop + Bc.h + 18)
        s.t(bx + cx * 3, f"LOS {los}", "sm b", anchor="middle", y=btop + Bc.h + 35)
    s.t(bx - 6, "1.00", "sm", anchor="end", y=btop + yl * 3 + 4)
    s.t(bx, "lane = one lane given up today; 2045 + = streetcar", "sm", y=btop + Bc.h + 58)
    s.t(bx, "sharing the road; own = streetcar in its own lane", "sm", y=btop + Bc.h + 76)
    for b in BULLETS[:2]: wrap(s, b, 50, bullet=True); s.y += 4
    s.y += 8; s.t(X0, "PEAK FLOW, BUSIEST BLOCK", "yr"); s.y += 24
    s.t(X0, "23,500 × 0.100 × 0.513 ÷ 0.92", "v"); s.y += 22
    s.t(X0, "= 1,311 veh/h of 1,900 veh/h", "v b"); s.y += 26
    s.t(X0, "Technical Check-In 2; Design Review 2, slide 7.", "sm")
    s.y = max(s.y, btop + Bc.h + 76) + 18

    # ---------------- s4 five-way: the screening scores as pixel bars, before and after
    s = Sec("s4_five_way", "04 Five-way intersection: Indiana Ave, N Patterson Ave and Inverness St NE on Corridor B. " + BULLETS[2] +
            " Today: five legs, three signal phases on a 100 s cycle, car delay 24.6 s per vehicle (LOS C), streetcar wait 27.1 s per pass. "
            "Recommended design: four legs, two phases on a 70 s cycle, car delay 16.3 s per vehicle (LOS B), streetcar wait about 2.3 s. "
            "Screening score out of 5: simplify and square 4.30, realign to 90 degrees 3.80, roundabout 3.70, dedicated lane 3.00, "
            "signal priority only 2.90, no change 2.40. Source: Technical Check-In 4."); S.append(s)
    head(s, "04", "FIVE-WAY", "Indiana Ave, N Patterson Ave, Inverness St NE")
    wrap(s, BULLETS[2], 80, bullet=True); s.y += 14
    y0 = s.y
    s.t(X0 + 15 * CW, "TODAY", "yr"); s.t(X0 + 31 * CW, "RECOMMENDED", "yr"); s.y += 26
    for k, a, b in [("Legs", "5", "4"), ("Signal", "3 phases, 100 s", "2 phases, 70 s"),
                    ("Car delay", "24.6 s, LOS C", "16.3 s, LOS B"), ("Streetcar", "27.1 s a pass", "about 2.3 s")]:
        s.add(s.y, f'<g class="l" @D@><text class="k" x="{X0}" y="{s.y:.1f}">{E(k)}</text><text class="mu" x="{X0 + 15 * CW:.1f}" y="{s.y:.1f}">{E(a)}</text>'
                   f'<text class="g b" x="{X0 + 31 * CW:.1f}" y="{s.y:.1f}">{E(b)}</text></g>'); s.y += 26
    s.y += 4; s.t(X0, "Technical Check-In 4. Planning level; Synchro not run yet.", "sm"); yl_ = s.y
    s.y = y0; x2 = 492
    s.t(x2, "SCREENING SCORE, OUT OF 5", "yr"); s.y += 26
    hbars(s, t, x2, [("Simplify + square", 4.30, "4.30"), ("Realign to 90°", 3.80, "3.80"), ("Roundabout", 3.70, "3.70"),
                     ("Dedicated lane", 3.00, "3.00"), ("Signal priority", 2.90, "2.90"), ("No change", 2.40, "2.40")],
          5.0, 180, "Simplify + square")
    s.y = max(s.y, yl_) + 14

    # ---------------- s5 map: pixel copy of the corridor map's overview, pointer to the live page
    s = Sec("s5_map", "05 The corridor map: Reynolds Railway Corridor Explorer. Both corridors in 2D and 3D, the station hubs, "
            f"the traffic results by segment and intersection, and a ride along each corridor. Live corridor map: {MAP_URL}. "
            "Pixel art of the map's ride view along Corridor A."); S.append(s)
    head(s, "05", "THE MAP", "Reynolds Railway Corridor Explorer")
    A = pix_photo("media/map/map-ride-view-phone.png", 70, 4, colors=14, crop=(0, 200, 500, 760))
    top = s.y - 30; place_pix(s, A, W - X0 - A.w, top, grow=1.8, mask=False)
    wrap(s, "Both corridors in 2D and 3D, the station hubs, the traffic results by segment and intersection, and a ride along each corridor.", 52)
    s.y += 10; wrap(s, "Each corridor also has a ride-through rendered in Google Earth Studio.", 52, "mu", lh=21); s.y += 30
    B.pointer(s, t, X0, 500, "LIVE CORRIDOR MAP (2D, 3D, RIDE-THROUGH)", MAP_URL)
    s.y = max(s.y, top + A.h) + 16

    # ---------------- s6 deliverables: a pixel track with a stop for each dated deliverable
    stops = [("Sep 28", "Design Review 1", "team"), ("Oct 21", "Check-In 2", "mine"), ("Nov 9", "Design Review 2", "team"),
             ("Nov 17", "Check-In 4", "mine"), ("Nov 20", "Route solver", "mine"), ("Nov 22", "Concept design", "mine")]
    s = Sec("s6_deliverables", "06 Deliverables, Fall 2026, in order: " + "; ".join(f"{a} 2026, {b}, {c}" for a, b, c in stops) +
            ". The Technical Check-In 3 slides, the corridor map and the route geometry are from November 2026. Pixel art of a streetcar line with a stop for each."); S.append(s)
    head(s, "06", "DELIVERABLES", "Fall 2026, in order")
    xs = [X0 + 78 + i * (W - 2 * X0 - 156) / (len(stops) - 1) for i in range(len(stops))]
    ty = s.y + 34
    # the track: two rails and ties, drawn as pixels (scale 3)
    tw_ = int((W - 2 * X0) / 3); im = Image.new("RGBA", (tw_, 9), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x in range(1, tw_, 5): d.rectangle([x, 0, x + 1, 8], fill=rgb(t["mut"]) + (255,))
    d.rectangle([0, 2, tw_ - 1, 2], fill=rgb(t["ink"]) + (255,)); d.rectangle([0, 6, tw_ - 1, 6], fill=rgb(t["ink"]) + (255,))
    Tr = Art(); Tr.img = im; Tr.scale = 3; Tr.rows_n = 9; Tr.w, Tr.h = tw_ * 3, 27
    place_pix(s, Tr, X0, ty - 13, grow=0.9, mask=False)
    for i, ((dt, name, by), x) in enumerate(zip(stops, xs)):
        col = t["gold"] if by == "mine" else t["lineb"]
        s.add(ty, f'<g class="l" @D@><rect x="{x - 9:.1f}" y="{ty - 9:.1f}" width="18" height="18" fill="{t["ink"]}"/>'
                  f'<rect x="{x - 5:.1f}" y="{ty - 5:.1f}" width="10" height="10" fill="{col}"/></g>')
        up = i % 2 == 0
        s.t(x, dt, "k", anchor="middle", y=ty - 26 if up else ty + 40)
        s.t(x, name, "b2", anchor="middle", y=ty - 46 if up else ty + 60)
    s.y = ty + 96
    s.add(s.y, f'<g class="l" @D@><rect x="{X0}" y="{s.y - 11:.1f}" width="12" height="12" fill="{t["gold"]}"/><text x="{X0 + 20}" y="{s.y:.1f}" class="mu">mine</text>'
               f'<rect x="{X0 + 90}" y="{s.y - 11:.1f}" width="12" height="12" fill="{t["lineb"]}"/><text x="{X0 + 110}" y="{s.y:.1f}" class="mu">team of four</text>'
               f'<text x="{W - X0}" y="{s.y:.1f}" class="sm" text-anchor="end">dates from the deliverables table below</text></g>')
    path = f"M{X0 + 30} {ty} L{W - X0 - 30} {ty}"
    s.car = (ty, f'<g class="car" opacity="0"><rect x="-21" y="-8" width="42" height="16" rx="3" fill="{t["ink"]}"/>'
                 f'<rect x="-16" y="-4" width="8" height="6" fill="{t["gold"]}"/><rect x="-4" y="-4" width="8" height="6" fill="{t["gold"]}"/><rect x="8" y="-4" width="8" height="6" fill="{t["gold"]}"/>'
                 f'<set attributeName="opacity" to="1" begin="@B@s" fill="freeze"/>'
                 f'<animateMotion dur="14s" begin="@B@s" repeatCount="indefinite" keyPoints="0;1;1;0;0" keyTimes="0;0.45;0.5;0.95;1" calcMode="linear" path="{path}"/></g>')
    s.y += 12
    return S


EXTRA = lambda t: (f'.num{{font-size:44px;font-weight:800;fill:{t["gold"]};letter-spacing:1px}}.hd{{font-size:22px;font-weight:700}}'
                   f'.tile{{font-size:15px;font-weight:800;fill:{t["bg"]};paint-order:stroke;stroke:{t["ink"]};stroke-width:4px}}'
                   f'.b2{{font-size:14px;font-weight:700}}')


def main():
    os.makedirs(OUT, exist_ok=True)
    for th, t in THEMES.items():
        for sec in content(t):
            sec.xcss += EXTRA(t)
            B.FOLD[0] = int(sec.y + 8)          # each opener draws in on its own, in about a second
            svg, H = B.render(sec, t, 0)
            assert not any(chr(c) in svg for c in (0x2013, 0x2014, 0x2015))
            p = os.path.join(OUT, f"{sec.name}_{th}.svg"); open(p, "w").write(svg)
            print(f"{sec.name}_{th}.svg  {H}px  {os.path.getsize(p) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
