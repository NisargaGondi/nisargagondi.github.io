"""The robot on the bridge, the gray swan who wants its box, and everything they carry."""
import json, random
import numpy as np
from pixels import *

P = {}
def part(name, w, h, draw):
    s = Canvas(w, h, CLEAR); draw(s); P[name] = s.a
def rows(name, r, key):
    s = Canvas(max(map(len, r)), len(r), CLEAR); s.sprite(0, 0, r, key); P[name] = s.a

# --- robot, in pieces, looking right
def head(s):
    s.rect(9, 2, 1, 4, "botd"); s.rect(8, 0, 3, 2, "red"); s.rr(0, 6, 21, 15, "bot", 1); s.rect(1, 6, 18, 1, "botl")
    s.rect(0, 7, 2, 13, "botd"); s.rect(1, 20, 19, 1, "botd"); s.rr(4, 9, 16, 8, "scr", 1)
part("head", 21, 21, head)
def eyes(name, f):
    s = Canvas(16, 8, CLEAR); f(s); P["eyes-" + name] = s.a
def pair(k):
    return lambda s: [k(s, x) for x in (3, 10)]
eyes("look", pair(lambda s, x: (s.rect(x, 2, 3, 4, "white"), s.rect(x + 2, 3, 1, 2, "ink"))))
eyes("up", pair(lambda s, x: (s.rect(x, 1, 3, 4, "white"), s.rect(x + 1, 1, 2, 2, "ink"))))
eyes("down", pair(lambda s, x: (s.rect(x, 3, 3, 4, "white"), s.rect(x + 1, 5, 2, 2, "ink"))))
eyes("shut", pair(lambda s, x: s.rect(x, 4, 3, 1, "white")))
eyes("happy", pair(lambda s, x: (s.px(x - 1, 4, "white"), s.px(x, 3, "white"), s.rect(x + 1, 2, 1, 1, "white"), s.px(x + 2, 3, "white"), s.px(x + 3, 4, "white"))))
eyes("flat", pair(lambda s, x: (s.rect(x, 3, 3, 3, "white"), s.rect(x + 2, 4, 1, 2, "ink"), s.rect(x - 1, 2, 5, 1, "scr"))))
eyes("sad", lambda s: (s.rect(3, 3, 3, 3, "white"), s.rect(10, 3, 3, 3, "white"), s.px(4, 5, "ink"), s.px(11, 5, "ink"), s.line(2, 3, 5, 2, "white"), s.line(10, 2, 13, 3, "white"), s.px(3, 3, "scr"), s.px(12, 3, "scr")))
eyes("zap0", lambda s: (s.line(3, 2, 6, 5, "liq"), s.line(6, 2, 3, 5, "liq"), s.line(10, 2, 13, 5, "liq"), s.line(13, 2, 10, 5, "liq")))
eyes("zap1", lambda s: (s.rect(2, 2, 5, 1, "red"), s.rect(3, 4, 4, 1, "liq"), s.rect(9, 3, 5, 1, "liq"), s.rect(10, 5, 4, 1, "gold")))
def body(s):
    s.rect(7, 0, 6, 2, "botd"); s.rr(1, 2, 18, 16, "bot", 1); s.rect(1, 3, 3, 14, "botd"); s.rect(2, 2, 15, 1, "botl"); s.rr(8, 5, 9, 6, "botl", 1); s.rect(9, 7, 2, 2, "liq"); s.rect(12, 7, 4, 1, "botd"); s.rect(12, 9, 3, 1, "botd")
part("body", 20, 18, body)
for i, (a, la, b, lb) in enumerate([(4, 7, 12, 7), (6, 7, 10, 5), (4, 5, 12, 7), (2, 7, 14, 5)]):
    def legs(s, a=a, la=la, b=b, lb=lb):
        for x, n in ((b, lb), (a, la)):
            s.rect(x, 0, 4, n - 2, "botd"); s.rect(x - 1, n - 2, 6, 2, "ink")
    part(f"legs{i}", 20, 7, legs)
part("arm-hold", 16, 5, lambda s: (s.rr(0, 0, 14, 5, "bot", 1), s.rect(1, 4, 12, 1, "botd"), s.rect(12, 1, 4, 3, "botl")))
part("arm-up", 14, 13, lambda s: (s.line(1, 10, 10, 1, "bot", 3), s.line(1, 12, 10, 3, "botd", 1), s.rect(9, 0, 4, 4, "botl")))
part("arm-down", 6, 13, lambda s: (s.rr(1, 0, 5, 10, "bot", 1), s.rect(1, 1, 1, 8, "botd"), s.rect(1, 9, 5, 3, "botl")))
part("arm-write", 13, 6, lambda s: (s.rr(0, 1, 10, 5, "bot", 1), s.rect(1, 5, 8, 1, "botd"), s.rect(9, 2, 4, 3, "botl")))
def box(s):
    s.rect(0, 0, 17, 13, "box"); s.rect(0, 0, 17, 1, "sand"); s.rect(14, 1, 3, 12, "boxd"); s.rect(0, 12, 17, 1, "boxd"); s.rect(6, 1, 3, 3, "sand")
    s.rect(2, 6, 10, 2, "white"); s.rect(3, 8, 8, 1, "white"); s.rect(3, 7, 8, 1, "beam"); [s.px(x, 9, "white") for x in (4, 6, 7, 9)]   # a pierogi
part("box", 17, 13, box)
part("book", 12, 11, lambda s: (s.rect(0, 0, 12, 11, "red"), s.rect(1, 1, 5, 9, "white"), s.rect(6, 1, 5, 9, "white"), s.rect(6, 1, 1, 9, "cardl"), [s.rect(2, y, 3, 1, "cardl") for y in (3, 5, 7)], [s.rect(8, y, 2, 1, "cardl") for y in (3, 5)]))
part("pen", 5, 6, lambda s: (s.line(4, 0, 1, 3, "gold", 2), s.px(0, 5, "ink"), s.px(1, 4, "ink")))
HAT = ["........kkkkkkk........", "......kkkkkkkkkkk......", ".....kkkkwwwwwkkkk.....", "....kkkkkwkwkwkkkkk....", "...kkkkkkwwwwwkkkkkk...", "..kkkkkkkkwwwkkkkkkkk..", ".kkkkkkkkkkkkkkkkkkkkk.", "kkyyyyyyyyyyyyyyyyyyykk", ".kkkkkkkkkkkkkkkkkkkkk."]
rows("hat", HAT, {"k": "hair", "w": "white", "y": "gold"})

# --- the gray swan, looking left: steel plates, a neck made of rings, and a red light behind the visor
KEY = {"g": "swan", "d": "swand", "l": "swanl", "k": "scr", "r": "red", "o": "gold", "p": "goldd", "i": "ink"}
HEADS = {
    "shut": ["......ddddd...", "....ddlllllgd.", "...kkkkkkllggd", "..okkkkrrkkggd", "ooookkkrrkkggd", "oooooo.kkkgggd", ".pppp..dggggd.", "........dddd.."],
    "open": ["......ddddd...", "....ddlllllgd.", "o..kkkkkkllggd", "ooookkkrrkkggd", ".oooookrrkkggd", "......kkkkgggd", ".ooookkdggggd.", "ooooo...dddd..", ".pp..........."],
    "honk": [".oo...ddddd...", ".oooddlllllgd.", "..ookkkkkllggd", "...ookkkrrkggd", "......kkrrkggd", ".ooookkkkkgggd", "ooooo..dggggd.", ".pp.....dddd.."],
    "away": ["...ddddd......", ".dglllllddd...", "dggllkkkkkkk..", "dggkkkkkkkkoo.", "dggkkrrrkkkooo", "dgggkkkk.ooooo", ".dggggd...ppp.", "..dddd........"],
}
BODY = ["...........................dd.", ".........................ddlgd", "...........dddddddddd..ddlggd.", ".........ddlllllllllldddggggd.", ".......ddlllllllllgggggggggd..", "......dlllllllgggggggggddddd..",
        ".....dlllgggggggggggdddgggggd.", "....dgggggggggggddddggggggdd..", "...ddddddddddddddgggggggddgd..", "...dllllggggggggggggdddgggd...", "...dgdggggggggggddddgggggd...", "...dggggggggddddgggggggdd.....",
        "....dgggggggggggggglgddd......", ".....ddggggggggggdddd.........", ".......dddddddddd............."]
LIFTED = ["...........................dd.", ".........................ddlgd", ".......................ddlggd.", "...........ddddddddd.ddlggggd.", "........dddggggggggddggggggd..", "......ddgggggggggggggggggdd...", "....ddggggggggggggggggggggd...",
          "...dllggggggggggggggggggggd...", "...dgdggggggggggggggggggdd....", "...dggggggggggggggggggd.......", "....dggggggggggggglgddd.......", ".....ddggggggggggdddd.........", ".......dddddddddd............."]
WING = ["..........dd.........dd.", ".........dlgd......ddlgd", "........dllgd....ddllggd", "........dlggd...dllgggd.", ".......dllggd.ddllgggd..", ".......dlggd.dllggggd.d.", "......dllggddllggggdddld", "......dlgggdllggggdddlgd", ".....dllggddlggggddllggd",
        ".....dlgggdllgggddllggd.", "....dllgggdlggggdllgggd.", "....dlggggdlgggddlgggd..", "...dllgggddggggdllggd...", "...dlggggdlgggddlggd....", "...dlggggdlggddlggd.....", "...dlgggddggddlgdd......", "....dggggggggggd........", ".....gggggggggg........."]
FARWING = ["dd........", "ddd.......", "dddd..d...", ".dddd.dd..", ".dddddddd.", "..ddddddd.", "..dddddddd", "...ddddddd", "...ddddddd", "....dddddd", "....dddddd", ".....ddddd", "......dddd"]
FEET = ["....dd.....dd..", "....dd.....dd..", "....dd.....dd..", ".iiiiii.iiiiii.", "iiiiiii.iiiiiii"]
def rings(s, xs, y0, w=6):
    """The neck, one row at a time: two rows of plate, then the joint."""
    for i, x in enumerate(xs):
        if i % 3 == 2: s.rect(x + 1, y0 + i, w - 2, 1, "swand")
        else: s.px(x, y0 + i, "swand"); s.px(x + 1, y0 + i, "swanl"); s.rect(x + 2, y0 + i, w - 3, 1, "swan"); s.px(x + w - 1, y0 + i, "swand")
def bend(s, x, y, low=False):
    """Where the neck turns into the back of the head. `low` is for a neck that comes down from above."""
    for dx, dy, n, k in ((0, 0, 4, "swand"), (0, 1, 1, "swanl"), (1, 1, 4, "swan"), (5, 1, 1, "swand"), (0, 2, 6, "swan"), (6, 2, 1, "swand"), (1, 3, 6, "swan"), (7, 3, 1, "swand"), (1, 4, 1, "swand"), (2, 4, 5, "swan"), (7, 4, 1, "swand")): s.rect(x + dx, y + (4 - dy if low else dy), n, 1, "swan" if low and k == "swanl" else k)
CROWN = {}                                                                 # where a pirate hat goes, for each pose
def swan(name, xs, y0, hx, hy, face, turn, up=False):
    s = Canvas(42, 41, CLEAR); s.sprite(15, 36, FEET, KEY)
    if up: s.sprite(4, 15, FARWING, KEY); s.sprite(17, 11, WING, KEY)
    s.sprite(10, 24 if up else 22, LIFTED if up else BODY, KEY); rings(s, xs, y0); turn(s); s.sprite(hx, hy, HEADS[face], KEY)
    P["swan-" + name] = s.a; CROWN[name] = [hx + (-2 if face == "away" else 1), hy - 4]
def level(s):
    for x, y, n, k in ((10, 8, 7, "swan"), (17, 8, 1, "swand"), (14, 7, 3, "swan"), (17, 7, 1, "swand"), (14, 6, 2, "swan"), (16, 6, 1, "swand")): s.rect(x, y, n, 1, k)
def back(s):
    for x, y, n, k in ((15, 8, 2, "swand"), (13, 9, 3, "swand"), (12, 10, 1, "swand"), (13, 10, 3, "swan"), (11, 11, 1, "swand"), (12, 11, 5, "swan"), (11, 12, 1, "swand"), (12, 12, 5, "swan"), (17, 12, 1, "swand"), (11, 13, 1, "swand"), (12, 13, 5, "swan"), (17, 13, 1, "swand")): s.rect(x, y, n, 1, k)
swan("listen", [15, 15, 15, 15, 15, 14, 14, 13, 13, 12, 12, 11, 11, 10, 10, 10, 10, 10, 11, 12, 13], 8, 1, 1, "shut", lambda s: bend(s, 13, 3))
swan("talk", [14, 14, 14, 14, 14, 13, 13, 12, 12, 11, 11, 10, 10, 10, 10, 10, 11, 12, 13], 10, 0, 3, "open", lambda s: bend(s, 12, 5))
swan("sign", [14, 14, 14, 14, 13, 13, 12, 12, 11, 11, 10, 10, 10, 10, 11, 12, 13], 12, 0, 5, "shut", lambda s: bend(s, 12, 7))
swan("win", [12, 12, 12, 12, 12, 12, 12, 11, 11, 11, 11, 11, 11, 11, 11, 11, 11, 12, 12, 13], 9, 1, 2, "honk", level, True)
swan("huff", [11, 11, 11, 10, 10, 10, 10, 10, 10, 10, 10, 10, 11, 12, 13], 14, 13, 6, "away", back)
def torn(a):
    """The picture breaking up: red to one side, green to the other, a few rows knocked sideways."""
    o = np.full_like(a, NONE)
    for y in range(a.shape[0]):
        k = {4: 3, 5: 3, 13: -2, 14: -2, 21: 2, 28: -3, 29: -3}.get(y, 0); xs = np.nonzero(a[y] != NONE)[0]
        for d, c in ((k - 1, "red"), (k + 1, "liq")):
            for x in xs:
                if 0 <= x + d < a.shape[1]: o[y, x + d] = IDX[c]
        for x in xs:
            if 0 <= x + k < a.shape[1] and (y % 3 or a[y, x] == IDX["red"]): o[y, x + k] = a[y, x]
    return o
P["swan-noise"] = torn(P["swan-talk"]); CROWN["noise"] = CROWN["talk"]
rows("tricorn", [".....kkkkk.....", "...kkkwkwkkk...", "..kkkkwwwkkkk..", ".kkkkkkkkkkkkk.", "kkyyyyyyyyyyykk", ".kkkkkkkkkkkkk."], {"k": "hair", "w": "white", "y": "gold"})

# --- water
for i, r in enumerate([["....w....", "..w.w.w..", ".ww.w.ww.", "wwwwwwwww"], ["w...w...w", ".w.....w.", "..w...w..", ".wwwwwww."], ["w.......w", ".........", ".w.....w.", "..wwwww.."], [".........", ".........", "w.......w", ".ww...ww."]]):
    rows(f"splash{i}", r, {"w": "water"})
rows("wake", ["w.ww.www.ww.www.w"], {"w": "rivh"})

# --- the bridge, with the city behind it
W, H, DECK = 280, 112, 74
def scene(season="summer"):
    c = Canvas(W, H, CLEAR, 21); r = random.Random(12); winter = season == "winter"
    c.bands([(0, CLEAR), (26, "air1"), (40, "air2"), (52, "air3"), (62, "air4")], 72, 9)
    for x in range(W):
        h = 60 - int(3 * np.sin(x / 31 + 1) + 2 * np.sin(x / 11)); c.rect(x, h, 1, 20, "hillfar")
    x = 8                                                                  # a pale skyline, so the two of them stay in front
    for w, t in ((11, 55), (13, 50), (9, 53), (15, 46), (12, 51), (10, 44), (18, 33), (13, 41), (12, 38), (17, 45), (11, 49), (14, 43), (10, 52), (13, 47), (12, 54), (16, 50), (10, 45), (14, 53), (12, 49), (13, 55)):
        c.rect(x, t, w, 30, "far"); c.rect(x + w - 3, t, 3, 30, "fard")
        if winter: c.rect(x, t - 1, w, 1, "snow")
        for yy in range(t + 3, 68, 4):
            for xx in range(x + 2, x + w - 3, 3):
                if r.random() < .34: c.px(xx, yy, "farw")
        x += w + r.choice([0, 0, 1])
    c.rect(0, 68, W, 6, "hill"); c.rect(0, 67, W, 1, "hilll")
    if season in ("fall", "spring"):
        q = random.Random(5)
        for x in range(0, W, 5): k = q.choice(("leafo", "leafr", "leafy", "leafo") if season == "fall" else ("bloom", "bloomd", "hill", "hill")); h = q.randrange(2, 5); c.rect(x, 68 - h, 4, h + 1, k)
    for y in range(82, H): c.rect(0, y, W, 1, "riv0" if y < 92 else "riv1" if y < 103 else "riv2")
    c.rect(0, 70, W, 4, "riv0")
    for _ in range(150): c.rect(r.randrange(W), r.randrange(83, H), r.choice([2, 3, 5, 7]), 1, "rivh" if r.random() < .5 else "riv2")
    # one of the Three Sisters: chain, hangers, towers
    for x0, x1 in ((-50, 52), (52, 228), (228, 330)):
        m, hw = (x0 + x1) / 2, (x1 - x0) / 2
        for x in range(max(0, x0), min(W, x1)):
            y = round(66 - 44 * ((x - m) / hw) ** 2); c.rect(x, y, 1, 1, "goldl"); c.rect(x, y + 1, 1, 2, "gold")
            if (x - x0) % 11 == 5: c.rect(x, y + 3, 1, DECK - y - 3, "goldd")
    for x in (49, 225):
        c.rect(x, 18, 7, DECK - 18, "gold"); c.rect(x + 5, 18, 2, DECK - 18, "goldd"); c.rect(x - 1, 16, 9, 3, "goldl"); c.rect(x + 2, 13, 3, 3, "gold")
        if winter: c.rect(x - 1, 15, 9, 1, "snow"); c.rect(x + 2, 12, 3, 1, "snow")
        for y in range(24, DECK - 4, 9): c.rect(x + 2, y, 2, 5, "goldd")
    c.rect(0, 64, W, 1, "gold")
    if winter: [c.rect(x, 63, 6, 1, "snow") for x in range(0, W, 7)]
    for x in range(0, W, 5): c.rect(x, 64, 1, DECK - 64, "goldd")
    c.rect(0, DECK, W, 2, "stone"); c.rect(0, DECK + 2, W, 5, "gold"); c.rect(0, DECK + 2, W, 1, "goldl"); c.rect(0, DECK + 7, W, 1, "goldd")
    for x in range(3, W, 8): c.px(x, DECK + 4, "goldd")
    c.rect(0, DECK + 8, W, 2, "riv2")
    return c
if __name__ == "__main__":
    for name in ("fall", "winter", "spring"): save(scene(name).a, "bridge-" + name, book=lights({**BASE, **SEASONS[name]}))
    c = scene(); c.save("bridge")
    def put(name, x, y):
        a = P[name]; h, w = a.shape; box_ = c.a[y:y + h, x:x + w]; box_[a != NONE] = a[a != NONE]
    for n, x, y in (("legs0", 70, 67), ("body", 70, 50), ("head", 70, 30), ("eyes-look", 74, 39), ("box", 87, 50), ("arm-hold", 76, 59), ("swan-listen", 176, 33)): put(n, x, y)
    c.save("bridge-still")
    spots = pack(None, P, 160, "robot", ("day", "night"), "", "robot.css", "rp")
    os.remove(os.path.join(ROOT, "_includes", "robot.css"))
    faces = Canvas(21 * 4, 21, CLEAR)                                      # its face four times, for the replay on the research page
    for i, e in enumerate(("look", "down", "happy", "flat")):
        for n, x, y in (("head", 21 * i, 0), ("eyes-" + e, 21 * i + 4, 9)):
            a = P[n]; h, w = a.shape; part_ = faces.a[y:y + h, x:x + w]; part_[a != NONE] = a[a != NONE]
    faces.save("faces")
    with open(os.path.join(ROOT, "_data", "robot.json"), "w") as f:
        json.dump({"at": spots, "crown": CROWN, "font": {k: v.split() for k, v in FONT5.items()}}, f, separators=(",", ":"))
