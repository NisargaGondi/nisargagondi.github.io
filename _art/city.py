"""The Pittsburgh panorama on the home page, once for every season, and the things that move in it."""
import random
import numpy as np
from pixels import *

W, H, OX = 900, 120, 125                # x runs from -125 to 775; the middle of the page is x=320
LIGHTS = ("day", "dawn", "gold", "dusk", "night", "glow")
L, R = -OX, W - OX

# --- sky: the top is the page itself, the colour gathers towards the horizon
sky = Canvas(200, H, CLEAR)
sky.bands([(0, CLEAR), (40, "air1"), (52, "air2"), (62, "air3"), (72, "air4")], 92, 8)
save(sky.a, "sky", LIGHTS, "city")

def panorama(season):
    rng = random.Random(7); leaves = random.Random(8); winter = season == "winter"
    c = Canvas(W, H, CLEAR, ox=OX); px, rect, line = c.px, c.rect, c.line
    def snow(x, y, w, over=True):
        """A line of snow on whatever is under it. Without `over` it fills only empty sky."""
        if winter:
            for i in range(w):
                if over or c.a[y, x + i + OX] == NONE: px(x + i, y, "snow")
                if over and w > 6 and (x * 5 + i * 3) % 7 < 4: px(x + i, y + 1, "snow")
    def tree(k):
        """The colour of one tree or bush: k in summer, and whatever the month makes of it otherwise."""
        n = leaves.random()
        if season == "fall": return "leafo" if n < .34 else "leafr" if n < .56 else "leafy" if n < .78 else k
        if season == "spring": return "bloom" if n < .24 else "bloomd" if n < .36 else k
        return k
    def top_(k=None):
        return {"leafo": "leafy", "leafr": "leafo", "leafy": "hilll", "bloom": "snow", "bloomd": "bloom"}.get(k, "hilll")

    # --- hills
    def ridge(base, amp, seed, k):
        r = random.Random(seed); ph = [r.random() * 6.3 for _ in range(4)]
        for x in range(L, R):
            h = base - amp * (.5 * np.sin(x / 61 + ph[0]) + .3 * np.sin(x / 23 + ph[1]) + .2 * np.sin(x / 9 + ph[2]))
            rect(x, int(h), 1, H, k)
    ridge(70, 5, 3, "hillfar"); ridge(76, 4, 11, "hillmid")

    # --- downtown
    def tower(x, w, top, k, kd, base=88, step=3, lit=.42):
        rect(x, top, w, base - top, k); rect(x + w - max(2, w // 4), top, max(2, w // 4), base - top, kd); snow(x, top - 1, w)
        for yy in range(top + 3, base - 3, step):
            for xx in range(x + 2, x + w - 1, 2):
                q = rng.random(); px(xx, yy, "win" if q < lit else "winx" if q < lit + .06 else "wind")
    for x, w, t in [(214, 14, 74), (226, 12, 68), (238, 10, 72), (398, 13, 70), (410, 12, 74), (420, 14, 78), (300, 16, 56), (346, 12, 58), (278, 10, 60), (380, 12, 62)]:
        tower(x, w, t, "b0", "b0d")
    tower(250, 14, 58, "stone", "stoned")                                    # Gulf Tower
    for i, (dx, w) in enumerate([(1, 12), (2, 10), (3, 8), (4, 6), (5, 4), (6, 2)]):
        rect(250 + dx, 57 - i, w, 1, "stone"); px(250 + dx + w - 1, 57 - i, "stoned"); px(250 + dx, 57 - i, "snow" if winter else "stone")
    px(257, 51, "lamp")
    tower(266, 13, 62, "stone", "stoned")                                    # Koppers
    for i in range(7): rect(266 + i // 2, 61 - i, 13 - 2 * (i // 2), 1, "copper"); snow(266 + i // 2, 61 - i, 3)
    tower(286, 21, 30, "b2", "b2d", lit=.36); rect(286, 30, 21, 2, "b2d"); snow(286, 29, 21); rect(293, 28, 1, 2, "ink"); rect(300, 27, 1, 3, "ink")   # U.S. Steel
    tower(312, 17, 40, "b1", "b1d")                                          # BNY Mellon
    for i, (dx, w) in enumerate([(1, 15), (2, 13), (2, 13), (3, 11), (4, 9)]): rect(312 + dx, 39 - i, w, 1, "b2"); snow(312 + dx, 39 - i, 2)
    rect(320, 32, 1, 3, "ink")
    tower(333, 14, 44, "stone", "stoned")                                    # Highmark Place
    for i in range(7): rect(333 + i, 43 - i, 14 - 2 * i, 1, "b1d"); snow(333 + i, 43 - i, 4 - i // 2)
    rect(339, 28, 2, 9, "grey"); rect(339, 24, 1, 4, "grey"); px(339, 23, "red")
    rect(354, 48, 21, 40, "b2"); rect(370, 48, 5, 40, "b2d")                 # PPG Place
    for xx in range(354, 376, 2): rect(xx, 50, 1, 38, "b1")
    for sx, sh in [(354, 6), (359, 9), (364, 11), (369, 9), (374, 6)]:
        for k in range(sh): px(sx, 48 - k, "b2")
        px(sx, 48 - sh, "white")
    snow(354, 47, 21, over=False)
    for yy in range(53, 86, 4):
        for xx in range(355, 374, 2):
            if rng.random() < .35: px(xx, yy, "win")
    tower(384, 8, 56, "b1", "b1d"); tower(391, 8, 51, "b1", "b1d"); tower(398, 7, 58, "b1", "b1d")     # Oxford Centre
    for x, w, t in [(222, 12, 80), (236, 14, 77), (252, 12, 80), (268, 16, 76), (288, 12, 79), (376, 13, 79), (392, 14, 77), (408, 13, 81)]: tower(x, w, t, "b1", "b1d")
    tower(304, 15, 74, "stone", "stoned"); tower(322, 15, 72, "stone", "stoned"); tower(340, 14, 74, "stone", "stoned")

    # --- the rivers
    for y in range(88, H):
        t = (y - 88) / (H - 88); rect(L, y, W, 1, "riv0" if t < .3 else "riv1" if t < .65 else "riv2")
    for _ in range(460):
        x, y, w = rng.randrange(L, R), rng.randrange(89, H), rng.choice([2, 3, 4, 6, 8])
        rect(x, y, w, 1, "rivh" if rng.random() < .55 else "riv1" if y < 98 else "riv2")
    if winter:                                                             # ice along the banks
        for _ in range(150):
            x, y, w = leaves.randrange(L, R), 89 + int(leaves.random() ** 2.2 * 24), leaves.choice([2, 3, 5, 7]); rect(x, y, w, 1, "park" if leaves.random() < .6 else "parkd")
    rect(L, 85, 226 - L, 4, "hill"); rect(L, 84, 218 - L, 1, "hilll"); rect(424, 85, W, 4, "hill"); rect(430, 84, W, 1, "hilll")

    # --- the Point
    for i in range(13):
        half = int(96 * (1 - (i / 13) ** 1.5)); rect(322 - half, 88 + i, 2 * half, 1, "park" if i < 9 else "parkd")
    rect(226, 87, 196, 2, "parkd")
    for x in range(230, 418, 5):
        if abs(x - 322) > 12: rect(x, 85, 3, 2, tree("hill")); px(x + 1, 84, top_())
    rect(306, 95, 32, 1, "path"); rect(303, 96, 38, 2, "path"); rect(306, 96, 32, 1, "rivh"); rect(318, 98, 8, 2, "path")
    mx, my = 290, 94                                                         # someone in a straw hat by the fountain
    rect(mx + 1, my - 11, 3, 1, "goldl"); rect(mx, my - 10, 5, 1, "goldl"); rect(mx, my - 9, 5, 1, "red"); rect(mx - 1, my - 8, 7, 1, "gold")
    rect(mx + 1, my - 7, 3, 2, "skin"); rect(mx, my - 5, 5, 4, "sand"); rect(mx + 2, my - 5, 1, 4, "white"); rect(mx + 1, my - 1, 1, 3, "sandd"); rect(mx + 3, my - 1, 1, 3, "sandd")
    if winter: rect(mx, my - 5, 5, 1, "red"); rect(mx + 3, my - 4, 1, 2, "redd")                   # with a scarf

    # --- two of the city's gold bridges
    def bridge(x0, x1, deck, rise):
        m = (x0 + x1) / 2; hw = (x1 - x0) / 2
        for x in range(x0, x1 + 1):
            y = round(deck - rise * (1 - ((x - m) / hw) ** 2)); px(x, y, "goldl"); px(x, y + 1, "gold"); px(x, y + 2, "goldd")
            if (x - x0) % 7 == 0: rect(x, y + 3, 1, deck - y - 3, "goldd")
        d0, n = x0 - 22, x1 - x0 + 44
        rect(d0, deck, n, 2, "gold"); rect(d0, deck + 2, n, 1, "goldd"); rect(d0, deck + 5, n, 1, "gold"); rect(d0, deck + 6, n, 1, "goldd")
        for x in range(x0 - 20, x1 + 22, 5): line(x, deck + 3, x + 2, deck + 4, "goldd")
        snow(d0, deck - 1, n)
        for x in (x0 - 2, x1 - 1): rect(x, deck + 7, 4, 9, "stone"); rect(x + 3, deck + 7, 1, 9, "stoned")
        for x in range(x0 - 6, x1 + 6, 3): rect(x, deck + 17 + (x % 4), 2, 1, "rivg")
    bridge(96, 196, 80, 22); bridge(448, 548, 80, 22)

    # --- the North Shore: the stadium, trees
    def stadium(x, y):
        for i in range(20):
            f = 1 - (i / 20) ** 2.2
            rect(x + 34 - int(34 * (1 - .16 * i / 20)), y - i, int(68 * (1 - .16 * i / 20)), 1, "b0" if i % 5 else "b0d")
        for i in range(9):                                                   # gold seats seen over the near stand
            rect(x + 14 + i, y - 19 + i, 40 - 2 * i, 1, "gold" if i % 3 else "goldd")
        rect(x + 6, y - 21, 12, 2, "b1"); rect(x + 50, y - 21, 12, 2, "b1"); snow(x + 6, y - 22, 12); snow(x + 50, y - 22, 12); snow(x + 24, y - 26, 20); rect(x + 24, y - 25, 20, 6, "b2"); rect(x + 25, y - 24, 18, 4, "win")
        for xx in (x + 4, x + 63): rect(xx, y - 30, 1, 12, "grey"); rect(xx - 2, y - 32, 5, 2, "lamp")
        for xx in range(x + 4, x + 64, 6): rect(xx, y - 6, 3, 6, "b1d")
    stadium(-92, 84)
    for x in range(L, 80, 4):
        if rng.random() < .8: h = rng.randrange(2, 5); rect(x, 85 - h, 4, h + 1, tree("hill")); px(x + 1, 84 - h, top_())

    # --- Mount Washington with the incline, and the North Side bank
    def bank(x0, x1, top, n, right):
        for x in range(x0, x1):
            t = int(top(x)); rect(x, t, 1, H, "hill"); rect(x, t, 1, 2 if right else 1, "hilll")
        for _ in range(n):
            x = rng.randrange(x0 + (12 if right else 0), x1); y = rng.randrange(min(H - 1, int(top(x)) + 4), H); k = tree("hilld"); rect(x, y, 3, 2, k); px(x + 1, y - 1, top_(k))
    bank(568, R, lambda x: max(34, 112 - int((x - 568) * .98)) if x < 690 else 34 + 3 * np.sin(x / 9), 700, True)
    bank(L, 70, lambda x: 98 + max(0, x) * .32 + 1.5 * np.sin(x / 11), 200, False)
    line(576, 113, 644, 46, "rail"); line(580, 114, 648, 47, "rail")
    for i in range(0, 68, 5): px(578 + i, int(113 - i * .985) + 1, "ink")
    rect(640, 36, 16, 10, "stone"); rect(652, 36, 4, 10, "stoned")
    for i in range(5): rect(638 + i, 35 - i, 20 - 2 * i, 1, "snow" if winter and i > 1 else "redd")
    for xx in (643, 647, 651): rect(xx, 40, 2, 3, "win")
    rect(572, 110, 14, 9, "stone"); rect(570, 109, 18, 1, "redd"); snow(570, 108, 18); rect(575, 113, 2, 3, "win"); rect(580, 113, 2, 3, "win")
    for x, w, h, k in ((668, 12, 9, "stone"), (684, 10, 12, "b1"), (699, 13, 8, "stone"), (716, 10, 10, "b0"), (731, 14, 8, "stone"), (749, 11, 11, "b1"), (764, 11, 8, "stone")):
        y = 36 - h; rect(x, y, w, h + 2, k); rect(x + w - 3, y, 3, h + 2, k + "d")
        for i in range(4): rect(x - 1 + i, y - 1 - i, w + 2 - 2 * i, 1, "snow" if winter and i else "redd" if k == "stone" else "b2")
        rect(x + 2, y + 3, 2, 3, "win"); rect(x + 6, y + 3, 2, 3, "win")
    return c.a

# --- river strip that closes every page
r = Canvas(240, 17, "riv1", 9); r.water(0)
for y in range(6): r.dith(0, y, 240, 1, CLEAR, 1 - (y + .6) / 6)
save(r.a, "river", ("day", "night"), "city")

# --- things that move
S = {}
def sprite(name, rows, key):
    s = Canvas(len(rows[0]), len(rows), CLEAR); s.sprite(0, 0, rows, key); S[name] = s.a
sprite("drone", ["ggggggg.ggggggg", "...k.......k...", "...kkkkkkkkk...", ".....kbbbk.....", "....kkkrkkk....", "...k.......k..."],
       {"g": "grey", "k": "ink", "w": "white", "b": "panel", "r": "red"})
sprite("tosun", [".....y.....", ".y...y...y.", "..y.....y..", "....yyy....", "...yyyyy...", "yy.yyyyy.yy", "...yyyyy...", "....yyy....", "..y.....y..", ".y...y...y.", ".....y....."], {"y": "goldl"})
sprite("tomoon", ["...kkkk....", "..kkk......", ".kkk.......", "kkkk.......", "kkkk.......", "kkkkk......", "kkkkkk...kk", ".kkkkkkkkkk", ".kkkkkkkkk.", "..kkkkkkk..", "....kkk...."], {"k": "ink"})
sprite("sat", ["ppp.www.ppp", "pbp.wyw.pbp", "pppkwwwkppp", "pbp.www.pbp", "ppp..k..ppp"], {"p": "panel", "b": "rivh", "w": "botl", "y": "gold", "k": "grey"})
sprite("car", [".rrrrrrr.", "rrwrwrwrr", "rrwrwrwrr", "ryyyyyyyr", ".kkkkkkk."], {"r": "red", "w": "win", "y": "goldl", "k": "ink"})
sprite("boat", ["......r........", "...wwwwwwww....", "..wbwbwbwbww...", "rrrrrrrrrrrrrrr", ".rrrrrrrrrrrrr."], {"r": "red", "w": "white", "b": "b2"})
sprite("jet", ["..w.....w..", ".www...www.", ".www....ww.", ".ww....www.", "..w....w.w.", ".w.....ww..", ".www..www..", ".www...www.", "wwwww.wwwww", "w.w.w..w.w."], {"w": "water"})
sprite("walker", ["....r...", "...bbbb.", "..bkkkkb", "..bkwkwb", "...bbbb.", "yyybbbb.", "yoyblbb.", "yyybbbb.", "...k..k."], {"r": "red", "b": "bot", "k": "ink", "w": "white", "l": "liq", "y": "box", "o": "sand"})
sprite("box", ["ooooooooo", "yyyyoyyyd", "yyyyoyyyd", "yyyyyyydd"], {"y": "box", "o": "sand", "d": "boxd"})
for n, P in (("cloud1", CLOUD1), ("cloud2", CLOUD2)):
    s = Canvas(max(p[0] + p[2] for p in P), len(P), CLEAR); s.cloud(0, 0, n == "cloud2", "puff", "puffsh"); S[n] = s.a
q = 15
s = Canvas(2 * q + 3, 2 * q + 3, CLEAR)
for y in range(-q - 1, q + 2):
    for x in range(-q - 1, q + 2):
        if x * x + y * y <= q * q + 5: s.px(x + q + 1, y + q + 1, "sun" if x + y < 10 else "sunl")
S["sun"] = s.a

# --- a small plane with something to say
def banner(text):
    w = width5(text); s = Canvas(w + 38, 13, CLEAR)
    s.sprite(0, 4, ["......rr...........", ".....rrrr..........", "k..rrrrrrrrrr...rr.", "kwrrrrwwrrrrrrrrrr.", "k.rrrrrrrrrrrrr....", "....yyyyyy.........", "....k...k.........."],
             {"r": "red", "k": "ink", "w": "win", "y": "gold"})
    s.rect(19, 7, 9, 1, "grey"); s.rect(27, 3, 1, 9, "grey"); s.rect(28, 2, w + 9, 11, "banner"); s.rect(28, 12, w + 9, 1, "bannerd"); s.rect(w + 37, 4, 1, 7, "banner")
    s.text5(32, 5, text, "bink"); return s.a
S["plane"] = banner("HIRE ME FROM MAY 2027")
for name, colours in SEASONS.items():
    pack(panorama(name), S, W, name, LIGHTS, "city", "city.css", "sp", lights({**BASE, **colours}))

# --- what comes down: snow, petals, leaves
F = {"winter": (("snow", "snow", "snow", "cardl"), 26), "spring": (("bloom", "bloom", "bloomd", "snow"), 11), "fall": (("leafo", "leafr", "leafy"), 9)}
for name, (kinds, n) in F.items():
    q = random.Random(12); s = Canvas(120, 120, CLEAR)
    for i in range(n):
        x, y, k = q.randrange(2, 117), q.randrange(2, 117), q.choice(kinds)
        s.px(x, y, k)
        if name != "winter" or i % 3 == 0: s.px(x + 1, y, k)
        if name == "fall" and i % 2: s.px(x + 1, y + 1, k)
    save(s.a, "falling-" + name, ("day", "night"), "city")
q = random.Random(3); s = Canvas(240, 90, CLEAR)
for _ in range(38): s.px(q.randrange(240), q.randrange(90), "star" if q.random() < .6 else "star1")
save(s.a, "stars", ("night",), "city")
