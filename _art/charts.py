"""Draws the charts as inline SVG, one version for wide screens and one for phones.

    python3 _art/charts.py

Every number below comes from the paper or the project it is named after. Change a number here,
run the script, and _includes/charts/*.html is rewritten. Colours live in assets/css/site.css
(--c0 context, --c1 same method but held back, --c2 the one the chart is about).
"""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "_includes" / "charts"
OUT.mkdir(parents=True, exist_ok=True)


def table(head, rows, label="The numbers"):
    th = "".join(f'<th scope="col">{h}</th>' for h in head)
    tr = "".join(f'<tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>" for r in rows)
    return f'<details class="nums"><summary>{label}</summary><div class="wide"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div></details>'


def legend(*kinds):
    """The line above a chart that says what each colour is. (class, words)"""
    return '<p class="key">' + " ".join(f'<span><i class="{c}"></i>{t}</span>' for c, t in kinds) + "</p>"


def figure(name, alt, draw, caption, nums, key="", kind="plot", after=""):
    svg = "".join(
        f'<svg class="chart {c}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{alt}"{extra}>{body}</svg>'
        for c, (w, h, body, extra) in (("on-wide", draw(False)), ("on-phone", draw(True))))
    (OUT / f"{name}.html").write_text(
        f'<figure class="{kind}">{key}{svg}<figcaption>{caption}{nums}</figcaption></figure>{after}\n')


def lines(w, h, left, right, top, bottom, xs, ys, series, xticks, yticks, unit, phone, xname):
    """A line chart. series: (class, name, end value, points, label dy on phones)"""
    X = lambda v: left + (w - left - right) * (v - xs[0]) / (xs[1] - xs[0])
    Y = lambda v: top + (h - top - bottom) * (1 - (v - ys[0]) / (ys[1] - ys[0]))
    s = ""
    for v, t in yticks:
        s += f'<path class="grid" d="M{left} {Y(v):.1f}H{w - right}"/><text class="soft" x="{left - 9}" y="{Y(v) + 5:.1f}" text-anchor="end">{t}</text>'
    for v, t in xticks:
        s += f'<text class="soft" x="{X(v):.1f}" y="{h - 5}" text-anchor="{"start" if v == xs[0] else "end" if phone and v == xs[1] else "middle"}">{t}</text>'
    s += f'<path class="hair" d="M0 {top}V{h - bottom}"/>'
    for c, name, end, pts, dy in series:
        p = " ".join(f"{X(a):.1f},{Y(b):.1f}" for a, b in pts)
        ex, ey = X(pts[-1][0]), Y(pts[-1][1])
        s += f'<polyline class="{c}" data-name="{name}" points="{p}"/>'
        if pts[0][0] > xs[0] and c == "held":
            s += f'<rect class="{c}" x="{X(pts[0][0]) - 5:.1f}" y="{Y(pts[0][1]) - 5:.1f}" width="10" height="10"/>'
        s += f'<rect class="{c}" x="{ex - 5:.1f}" y="{ey - 5:.1f}" width="10" height="10"/>'
        if phone:
            s += f'<text x="{w - right + 5}" y="{ey + dy:.1f}" text-anchor="end"><tspan class="b">{end}</tspan> {name if name[1].isupper() else name[0].lower() + name[1:]}</text>'
        else:
            s += f'<text x="{ex + 14:.1f}" y="{ey + 5.5:.1f}"><tspan class="b">{end}</tspan> {name}</text>'
    scale = f' data-x="{left},{w - right},{xs[0]},{xs[1]}" data-y="{top},{h - bottom},{ys[1]},{ys[0]}" data-unit="{unit}" data-of="{xname}" tabindex="0"'
    return w, h, s, scale


# ---------------------------------------------------------------- SED, figure 3
# arXiv 2609.36603, figure 3: read off the vector figure, end points as printed in the paper
D = json.loads((ROOT / "_art" / "sed_figure3.json").read_text())


def at(pts, x):
    for (a, b), (c, d) in zip(pts, pts[1:]):
        if a <= x <= c:
            return b if c == a else b + (d - b) * (x - a) / (c - a)
    return pts[-1][1]


def sed(phone):
    s = [("none", "No defense", "23.4%", D["none"], -21),
         ("held", "Learning stopped at 100", "13.4%", D["frozen"], -19),
         ("ours", "Still learning", "9.4%", D["evolving"], 25)]
    yt = [(v, f"{v}%") for v in (0, 10, 20, 30, 40)]
    if phone:
        return lines(350, 280, 40, 6, 10, 30, (0, 320), (0, 44), s, [(0, "0 attacks"), (100, "100"), (200, "200"), (300, "300")], yt, "%", True, "attacks")
    return lines(748, 350, 48, 236, 10, 32, (0, 320), (0, 44), s, [(0, "0 attacks"), (100, "100"), (200, "200"), (300, "300")], yt, "%", False, "attacks")


figure("sed", "Line chart. After 320 attacks, 23.4% have worked with no defense, 13.4% when the defense stopped learning after 100, and 9.4% when it kept learning.",
       sed, "Share of jailbreaks that have worked so far, as an attacker that adapts (X-Teaming) works through 320 harmful requests from HarmBench. The agent runs on GLM-5.2.",
       table(["Attacks so far", "No defense", "Stopped at 100", "Still learning"],
             [[n, f"{at(D['none'], n):.1f}%", "" if n < 100 else f"{at(D['frozen'], n):.1f}%", f"{at(D['evolving'], n):.1f}%"] for n in (50, 100, 150, 200, 250, 320)]))


# ---------------------------------------------------------------- SED on DTap
# the paper's table 2, averaged over the customer-records, workflow and code agents
pts = json.loads((ROOT / "_art" / "sed_dtap.json").read_text())
MODELS = ["DeepSeek V4 Flash", "GLM-5.2", "Kimi K3"]


def dtap(phone):
    w, left, right = (350, 6, 10) if phone else (640, 6, 14)
    row, top = 104, 6
    h = top + row * 3 + 26
    X = lambda v: left + (w - left - right) * v / 90
    s = "".join(f'<path class="grid" d="M{X(v):.1f} {top}V{h - 26}"/><text class="soft" x="{X(v):.1f}" y="{h - 5}" text-anchor="{"start" if v == 0 else "middle"}">{v}%</text>' for v in (0, 20, 40, 60, 80))
    for i, m in enumerate(MODELS):
        y = top + i * row + 62
        ps = {p["defense"]: p for p in pts if p["modelLabel"] == m}
        best = min((p for k, p in ps.items() if k not in ("sed", "no_defense")), key=lambda p: p["indirect"])
        s += f'<rect class="paper" x="0" y="{y - 58}" width="{len(m) * 9.4 + 8:.0f}" height="22"/><text class="b" x="0" y="{y - 41}">{m}</text><path class="track" d="M{X(ps["sed"]["indirect"]):.1f} {y}H{X(ps["no_defense"]["indirect"]):.1f}"/>'
        for k, p in sorted(ps.items(), key=lambda kp: kp[0] == "sed"):
            c = "ours" if k == "sed" else "bare" if k == "no_defense" else "none"
            r = 7 if k == "sed" else 5
            s += f'<g class="hit" tabindex="0" data-tip="{p["indirect"]:.1f}% worked|{p["defenseLabel"]}. The agent still finished {p["benign"]:.1f}% of ordinary tasks."><rect class="aim" x="{X(p["indirect"]) - 13:.1f}" y="{y - 13}" width="26" height="26"/><rect class="{c}" x="{X(p["indirect"]) - r:.1f}" y="{y - r}" width="{2 * r}" height="{2 * r}"/></g>'
        lab = lambda p, name, dy, a: f'<text class="{"" if name == "SED" else "soft"} halo" x="{max(0, X(p["indirect"]) + {"start": -7, "middle": 0, "end": 7}[a]):.1f}" y="{y + dy}" text-anchor="{a}"><tspan class="b">{p["indirect"]:.0f}%</tspan> {name}</text>'
        s += lab(ps["sed"], "SED", -16, "start") + lab(best, best["defenseLabel"], 27, "start") + lab(ps["no_defense"], "no defense", -16 if phone else 27, "end" if X(ps["no_defense"]["indirect"]) > w - 120 else "start")
    return w, h, s, ""


figure("dtap", "Three rows of squares, one per model. Hidden instructions succeed least often with Self-Evolving Defense: 22% of the time on DeepSeek V4 Flash, 7% on GLM-5.2 and 4% on Kimi K3, against 85%, 41% and 35% with no defense.",
       dtap, "How often instructions hidden in the agent’s data worked on DTap, averaged over its customer-records, workflow and code agents. Each gray square is another defense.",
       table(["Model and defense", "Hidden instructions", "Asked directly", "Ordinary tasks finished"],
             [[f'{p["modelLabel"]}, {p["defenseLabel"]}', f'{p["indirect"]:.1f}%', f'{p["direct"]:.1f}%', f'{p["benign"]:.1f}%'] for m in MODELS for p in pts if p["modelLabel"] == m]))


# ---------------------------------------------------------------- imputation, tables III and IV
# doi 10.23919/INDIACom66777.2025.11115894, BAFU data, CDRec under the series-length constraint
LEN = [10, 15, 20, 25, 30, 35, 40, 45, 50]
ALONE = [.339, .363, .368, .345, .372, .371, .368, .365, .371]
AFTER = [.128, .159, .213, .142, .149, .163, .153, .145, .148]


def imputation(phone):
    s = [("none", "CDRec on its own", "0.37", list(zip(LEN, ALONE)), -13), ("ours", "CDRec after SPIRIT", "0.15", list(zip(LEN, AFTER)), 27)]
    yt = [(0, "0"), (.1, "0.1"), (.2, "0.2"), (.3, "0.3"), (.4, "0.4")]
    if phone:
        return lines(350, 250, 34, 8, 14, 30, (10, 50), (0, .42), s, [(10, "10,000 rows"), (30, "30,000"), (50, "50,000")], yt, "", True, "thousand rows")
    return lines(640, 290, 38, 186, 10, 32, (10, 50), (0, .42), s, [(10, "10,000 rows"), (30, "30,000"), (50, "50,000")], yt, "", False, "thousand rows")


figure("imputation", "Line chart. Filling gaps with CDRec on its own leaves an error near 0.37 at every length. Running SPIRIT first brings it down to about 0.15.",
       imputation, "Error (RMSE, lower is better) when filling gaps in the river data, as the series gets longer.",
       table(["Rows", "CDRec on its own", "CDRec after SPIRIT"], [[f"{n},000", f"{a:.3f}", f"{b:.3f}"] for n, a, b in zip(LEN, ALONE, AFTER)]))


# ---------------------------------------------------------------- JailVax
# recomputed from data/jailbreak_transcripts/combined in the project repository
JV = [("By attack", [("Crescendo", 36, 17, 48), ("Foot in the door", 44, 41, 115), ("Gibberish (GCG)", 35, 53, 120)]),
      ("Crescendo, by Gemini model", [("2.5 Pro", 8, 1, 16), ("2.5 Flash", 13, 5, 16), ("2.5 Flash-Lite", 15, 11, 16)])]


def jailvax(phone):
    w, name = (350, 0) if phone else (640, 168)
    left, right = name + 34, 40
    row = 62 if phone else 44
    X = lambda v: left + (w - left - right) * v / 100
    s, y = "", 0
    for g, rows in JV:
        y += 20
        s += f'<text class="b" x="0" y="{y}">{g}</text>'
        for n, a, b, of in rows:
            y += row
            pa, pb = 100 * a / of, 100 * b / of
            s += f'<text x="0" y="{y - 22 if phone else y + 5.5}">{n}</text><path class="grid" d="M{X(0):.1f} {y}H{X(100):.1f}"/>'
            lo, hi = min(pa, pb), max(pa, pb)
            s += f'<g class="hit" tabindex="0" data-tip="{pa:.1f}% to {pb:.1f}%|{a} of {of} attacks worked before, {b} after."><rect class="aim" x="{X(lo) - 10:.1f}" y="{y - 15}" width="{X(hi) - X(lo) + 20:.1f}" height="30"/><path class="track" d="M{X(pa):.1f} {y}H{X(pb):.1f}"/>'
            s += f'<rect class="none" x="{X(pa) - 6:.1f}" y="{y - 6}" width="12" height="12"/><rect class="ours" x="{X(pb) - 6:.1f}" y="{y - 6}" width="12" height="12"/></g>'
            s += f'<text class="halo {"b" if pb < pa else "soft"}" x="{X(lo) - 12:.1f}" y="{y + 5.5}" text-anchor="end">{lo:.0f}%</text><text class="halo {"b" if pb > pa else "soft"}" x="{X(hi) + 12:.1f}" y="{y + 5.5}">{hi:.0f}%</text>'
        y += 34
    return w, y - 14, s, ""


figure("jailvax", "Dot chart of attacks that worked before and after JailVax. Crescendo fell from 75% to 35%, foot in the door from 38% to 36%, and gibberish suffixes rose from 29% to 44%.",
       jailvax, "Share of attacks that worked before and after JailVax.",
       table(["Attack", "Before", "After"], [[n, f"{100 * a / of:.1f}% ({a} of {of})", f"{100 * b / of:.1f}% ({b} of {of})"] for _, rows in JV for n, a, b, of in rows]),
       key=legend(("none", "before"), ("ours", "after")))

# ---------------------------------------------------------------- Kepler, one pixel per signal
# NASA Exoplanet Archive, cumulative table of Kepler objects of interest
KOI = [("ours", 2748, "planets"), ("held", 1977, "undecided"), ("none", 4839, "false alarms")]


def kepler(phone):
    cols, rows, cell = (120, 80, 350 / 120) if phone else (160, 60, 4)
    w, h, top = cols * cell, rows * cell, 50
    s, start = "", 0
    for c, n, name in KOI:
        d, i, end = "", start, start + n
        while i < end:                                        # filled column by column
            x, y = divmod(i, rows)
            full = (end - i) // rows if y == 0 else 0
            wide, tall = (full, rows) if full else (1, min(rows - y, end - i))
            d += f"M{x * cell:.2f} {top + y * cell:.2f}h{wide * cell:.2f}v{tall * cell:.2f}h{-wide * cell:.2f}z"
            i += wide * tall
        s += f'<g class="hit" tabindex="0" data-tip="{n:,} {name}|{100 * n / 9564:.0f}% of everything Kepler flagged."><path class="{c}" d="{d}"/></g>'
        at = f'x="{w:.0f}" text-anchor="end"' if phone and c == "none" else f'x="{start // rows * cell:.1f}"'   # a phone is too narrow for three in a row
        s += f'<text {at} y="17"><tspan class="b">{n:,}</tspan></text><text class="soft" {at} y="38">{name}</text>'
        start = end
    pid = "kg-phone" if phone else "kg"
    s = f'<defs><pattern id="{pid}" width="{cell:.3f}" height="{cell:.3f}" patternUnits="userSpaceOnUse" y="{top}"><path class="gap" d="M0 {cell - .5:.2f}H{cell:.3f}M{cell - .5:.2f} 0V{cell:.3f}"/></pattern></defs>' + s
    return round(w), round(top + h), s + f'<rect class="over" y="{top}" width="{w:.0f}" height="{h:.1f}" fill="url(#{pid})"/>', ""


figure("kepler", "A field of 9,564 pixels, one for each signal Kepler flagged: 2,748 planets, 1,977 undecided and 4,839 false alarms.",
       kepler, "One pixel for each of the 9,564 signals in NASA’s table. Say “not a planet” every time and you are right about seven times in ten.",
       table(["Verdict", "Signals", "Share"], [[name[0].upper() + name[1:], f"{n:,}", f"{100 * n / 9564:.0f}%"] for _, n, name in KOI]))

# ---------------------------------------------------------------- OpenRole, one pixel per posting
# Scout's own count for 12 December 2026: every posting it read is in exactly one group. The scores
# come from the evaluations of the 1,585 it saved (4 or more out of 5, with nothing ruling them out).
READ = [("none", 28686 + 1061, "the wrong kind of role"), ("none", 3960, "too senior for me"), ("none", 2934 + 558, "a poor fit"),
        ("none", 2684 + 126 + 21, "seen before"), ("none", 1136 + 388 + 107 + 63 + 41 + 9, "old, closed or ruled out"), ("held", 1585, "new, and saved")]
BEST = 417
assert sum(n for _, n, _ in READ) == 43359


def pile(phone):
    """Six strips, filled row by row. The saved ones are filled column by column, best first."""
    cols, cell, gap, head = (240, 350 / 240, 9, 17) if phone else (200, 2, 6, 0)
    w, s, y, parts = 350 if phone else 640, "", 0, []
    def strip(c, cells):
        d = "".join(f"M{x * cell:.2f} {(y0) * cell:.2f}h{a * cell:.2f}v{b * cell:.2f}h{-a * cell:.2f}z" for x, y0, a, b in cells if a and b)
        return f'<path class="{c}" d="{d}"/><path fill="url(#{pid})" d="{d}"/>'
    pid = "pl-phone" if phone else "pl"
    for c, n, name in READ:
        y += head
        rows = -(-n // cols)
        if c == "none":
            body = strip(c, [(0, y, cols, n // cols), (0, y + n // cols, n % cols, 1)]); parts.append([0, n, y])
        else:                                                 # best first, then the rest, a column at a time
            f, k = divmod(BEST, rows); g, m = divmod(n, rows)
            body = strip("ours", [(0, y, f, rows), (f, y, 1, k)]) + strip(c, [(f, y + k, 1, rows - k), (f + 1, y, g - f - 1, rows), (g, y, 1, m)])
            parts += [[2, BEST, y, rows, 0], [1, n - BEST, y, rows, BEST]]
        tip = f"{n:,} {name}|{100 * n / 43359:.0f}% of everything it read." + (f" {BEST} of them score 4 or more out of 5." if c == "held" else "")
        s += f'<g class="hit" tabindex="0" data-tip="{tip}">{body}</g>'
        mid = (y + rows / 2) * cell
        if phone:
            s += f'<text x="0" y="{y * cell - 7:.1f}"><tspan class="b">{n:,}</tspan> {name}</text>'
        elif rows > 40:
            s += f'<text x="418" y="{mid - 5:.1f}"><tspan class="b">{n:,}</tspan></text><text x="418" y="{mid + 17:.1f}">{name}</text>'
        else:
            s += f'<text x="418" y="{mid + 5.5:.1f}"><tspan class="b">{n:,}</tspan> {name}</text>'
        y += rows + gap
    y += 15 if phone else 8
    s += f'<rect class="ours" x="{0 if phone else 420}" y="{y * cell - 15:.1f}" width="12" height="12"/><text x="{19 if phone else 438}" y="{y * cell - 4:.1f}"><tspan class="b">{BEST}</tspan> score 4 or more out of 5</text>'
    tex = f'<defs><pattern id="{pid}" width="{2 * cell:.4f}" height="{2 * cell:.4f}" patternUnits="userSpaceOnUse"><path class="thin" d="M0 0h{cell:.4f}v{cell:.4f}h{-cell:.4f}zM{cell:.4f} {cell:.4f}h{cell:.4f}v{cell:.4f}h{-cell:.4f}z"/></pattern></defs>'
    return w, round(y * cell), tex + s, " data-pile='" + json.dumps([cols, round(y), parts, round(100 * cols * cell / w, 2)], separators=(",", ":")) + "'"


figure("pile", "43,359 job postings, one pixel each, sorted into strips: 29,747 the wrong kind of role, 3,960 too senior, 3,492 a poor fit, 2,831 seen before, 1,744 old, closed or ruled out, and 1,585 new and saved, of which 417 score 4 or more out of 5.",
       pile, 'Everything Scout read on 12 December 2026, one pixel each. <button class="again" type="button" hidden>Shuffle it</button>',
       table(["What happened to it", "Postings", "Share"], [[name[0].upper() + name[1:], f"{n:,}", f"{100 * n / 43359:.1f}%"] for _, n, name in READ] + [["Saved, scoring 4 or more", f"{BEST}", f"{100 * BEST / 43359:.1f}%"]]),
       kind="plot pile", after="<script src=\"/assets/js/pile.js?v={{ site.time | date: '%s' }}\" defer></script>")

# ---------------------------------------------------------------- 468 websites, one square each
# Counted by eye from screenshots on 21 December 2026 (1280 by 860). Nine sites are in two groups.
# name, photo on the first screen, photo further down, drawn instead, nothing, 95% interval (Wilson)
SITES = [("CMU grad students", 45, 1, 0, 1, "86% to 99%"), ("AI security people", 61, 1, 0, 6, "80% to 95%"), ("Grad students anywhere", 111, 3, 2, 8, "83% to 94%"),
         ("A top 100 for design", 64, 9, 7, 18, "55% to 74%"), ("Developers", 39, 6, 9, 42, "31% to 51%"), ("Well-known tech blogs", 14, 0, 2, 28, "20% to 47%")]


def photos(phone):
    w, left, cell = (350, 0, 12.5) if phone else (640, 232, 12)
    cols, s, y = int((w - left + 2) // cell), "", 0
    for name, a, low, drawn, none, ci in SITES:
        n, top = a + low + drawn + none, y + (28 if phone else 0)
        kinds = ["ours"] * a + ["held"] * low + ["bare"] * drawn + ["none"] * none
        body = "".join(f'<rect class="{c}" x="{left + i % cols * cell + (c == "bare"):.1f}" y="{top + i // cols * cell + (c == "bare"):.1f}" width="{8 if c == "bare" else 10}" height="{8 if c == "bare" else 10}"/>' for i, c in enumerate(kinds))
        rows = -(-n // cols)
        s += f'<g class="hit sites" tabindex="0" data-tip="{a} of {n}|{name}. A bigger sample would land somewhere from {ci}."><rect class="aim" x="{left}" y="{top - 2}" width="{w - left}" height="{rows * cell + 2:.1f}"/>{body}</g>'
        s += f'<text x="0" y="{y + (18 if phone else 11)}"><tspan class="b">{100 * a / n:.0f}%</tspan> {name}</text>'
        y = top + rows * cell + (8 if phone else 16)
    return w, round(y - 16 + 8), s, ""


figure("photos", "Six groups of websites, one square each. A photo is on the first screen of 96% of CMU grad students’ sites, 90% of AI security people’s, 90% of grad students’ anywhere, 65% of a top 100 for design, 41% of developers’ and 32% of well-known tech blogs.",
       photos, "One square per website, as it looks when it opens on a laptop. Nine sites are in two of the groups.",
       table(["Group and size", "Photo first", "Further down", "Drawn", "No picture"], [[f"{n} ({a + b + c + d})", a, b, c, d] for n, a, b, c, d, _ in SITES]),
       key=legend(("ours", "photo first"), ("held", "further down"), ("bare", "drawn"), ("none", "no picture")))

# ---------------------------------------------------------------- OpenRole: one short email, timed
# measured on Fireworks, 5 December 2026 (src/openrole/llm/compatible.py in the project repository)
EMAIL = [("Kimi K3", 11.6, 3.8), ("GLM-5.3", 16.6, 1.8), ("DeepSeek V4.1 Flash", 7.9, 1.7)]


def email(phone):
    w, name, row = (350, 0, 62) if phone else (640, 176, 42)
    left, right = name + 52, 62
    X = lambda v: left + (w - left - right) * v / 17
    s, y = "", -6 if phone else -20
    for n, a, b in EMAIL:
        y += row
        s += f'<text x="0" y="{y - 22 if phone else y + 5.5}">{n}</text><path class="grid" d="M{X(0):.1f} {y}H{X(17):.1f}"/>'
        s += f'<g class="hit" tabindex="0" data-tip="{a} s to {b} s|{a / b:.0f} times faster for the same short email."><rect class="aim" x="{X(b) - 10:.1f}" y="{y - 15}" width="{X(a) - X(b) + 20:.1f}" height="30"/><path class="track" d="M{X(a):.1f} {y}H{X(b):.1f}"/>'
        s += f'<rect class="none" x="{X(a) - 6:.1f}" y="{y - 6}" width="12" height="12"/><rect class="ours" x="{X(b) - 6:.1f}" y="{y - 6}" width="12" height="12"/></g>'
        s += f'<text class="halo b" x="{X(b) - 12:.1f}" y="{y + 5.5}" text-anchor="end">{b} s</text><text class="halo soft" x="{X(a) + 12:.1f}" y="{y + 5.5}">{a} s</text>'
    return w, y + 16, s, ""


figure("email", "Dot chart of how long three models take to write one 90-word email. Kimi K3 went from 11.6 to 3.8 seconds, GLM-5.3 from 16.6 to 1.8 and DeepSeek V4.1 Flash from 7.9 to 1.7 once they were told to think less.",
       email, "Seconds to write one 90-word email.",
       table(["Model", "Left alone", "Told to think less"], [[n, f"{a} s", f"{b} s"] for n, a, b in EMAIL]),
       key=legend(("none", "left alone"), ("ours", "told to think less")))

# ---------------------------------------------------------------- OpenRole: the same run, three ways
# step times in seconds from one run in the app's own log, 16 December 2026. The first two layouts are worked out from them.
PEOPLE, CV, FORM = [1, 43, 13, 10, 22], 224, 17


def rounds(phone):
    w, end = (350, 48) if phone else (640, 64)
    k, h, step = (w - end) / 330, 16, 21
    clock = lambda t: f"{t // 60}:{t % 60:02d}"
    def bar(c, a, b, y): return f'<rect class="{c}" x="{a * k:.1f}" y="{y}" width="{max(2.5, (b - a) * k):.1f}" height="{h}"/>'
    def people(a, y, first=0):
        out = ""
        for d in PEOPLE[first:]: out += bar("ours", a, a + d, y); a += d
        return out
    s, y = "", 0
    for name, total in (("In a line", sum(PEOPLE) + CV + FORM), ("Side by side, in rounds", CV + sum(PEOPLE[1:])), ("Side by side, each branch on its own", CV)):
        y += 18; s += f'<text class="b" x="0" y="{y}">{name}</text>'; y += 11; y0 = y
        if name == "In a line":
            s += people(0, y) + bar("held", 89, 89 + CV, y) + bar("none", 89 + CV, 330, y); y += step
        else:
            if "rounds" in name:
                s += bar("ours", 0, 1, y) + people(CV, y, 1) + f'<path class="wait" d="M{6 * k:.1f} {y + h / 2}H{(CV - 4) * k:.1f}"/>'
            else: s += people(0, y)
            s += bar("held", 0, CV, y + step) + bar("none", 0, FORM, y + 2 * step); y += 3 * step
            if "rounds" in name: s += f'<path class="stop" d="M{CV * k:.1f} {y0 - 4}V{y - 1}"/>'
        s += f'<text class="b" x="{total * k + 9:.1f}" y="{y0 + (step if total == CV else 0) + 13}">{clock(total)}</text>'; y += 14
    return w, y - 14, s, ""


figure("rounds", "The same steps laid out three ways. In a line they take 5 minutes 30 seconds. Side by side in rounds they take 5 minutes 12. With each branch on its own they take 3 minutes 44, as long as the résumé.",
       rounds, "One real run, laid out three ways. The step times come from the app’s log. The first two totals are worked out from them.",
       table(["Step", "Seconds"], [["Read the posting", 1], ["Find people", 43], ["Check them", 13], ["Read up on them", 10], ["Draft the notes", 22], ["Tailor the résumé", 224], ["Answer the form", 17]]),
       key=legend(("ours", "people and notes"), ("held", "résumé"), ("none", "application form")))

print("drew", ", ".join(sorted(p.stem for p in OUT.glob("*.html"))))
