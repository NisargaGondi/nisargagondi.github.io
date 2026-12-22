"""Palette and drawing tools for the site's pixel art.

Every picture is a grid of colour *names*. The same grid is saved once per
palette, which is how the site gets day and night (and dawn, golden hour and
dusk for the city) from a single drawing.
"""
import os, random
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "art")
CLEAR = "clear"

# name: (day, night)
BASE = {
    # sky inside the tiles, top to horizon
    "sky0": ("#82c8e5", "#0c1633"), "sky1": ("#97d2ea", "#121e42"), "sky2": ("#b0ddf0", "#1a2950"),
    "sky3": ("#cbe9f5", "#263760"), "sky4": ("#e4f4fa", "#36497a"),
    # sky behind the city: it starts as the page itself and deepens towards the horizon
    "air1": ("#f1f9fc", "#0f1731"), "air2": ("#e0f2f9", "#141e3d"), "air3": ("#cbe9f5", "#1b284d"), "air4": ("#b3deef", "#253560"),
    "star": ("#82c8e5", "#dbe6ff"), "star1": ("#97d2ea", "#8fa3d6"),
    "cloud": ("#ffffff", "#22315c"), "cloudsh": ("#dbeff8", "#1b284e"), "puff": ("#d3ebf5", "#1c2a52"), "puffsh": ("#bfe0ee", "#16224a"),
    "hillfar": ("#a3c9cf", "#1b2c4d"), "hillmid": ("#7fb39f", "#172840"), "hill": ("#5b9a6d", "#13232f"), "hilld": ("#467f58", "#0e1b26"), "hilll": ("#7bb57f", "#1c3340"),
    "b0": ("#a5bfce", "#22335c"), "b0d": ("#93afc0", "#1c2b50"), "b1": ("#7f9fb3", "#1a2849"), "b1d": ("#6c8da2", "#15213e"), "b2": ("#4f7187", "#111b35"), "b2d": ("#41617a", "#0d162c"),
    "win": ("#d4e8f1", "#ffd87a"), "wind": ("#b9d3e0", "#2a3b66"), "winx": ("#c7deea", "#f0b44c"),
    "stone": ("#d9cdb8", "#2c3352"), "stoned": ("#c2b49c", "#232a47"), "copper": ("#6fae98", "#1f3a4a"),
    "gold": ("#f3b62f", "#d99a2a"), "goldd": ("#c98d18", "#9a681b"), "goldl": ("#ffd66b", "#ffc65a"),
    "riv0": ("#4a96ba", "#0f1e40"), "riv1": ("#3d86ab", "#0c1936"), "riv2": ("#33789c", "#09142c"), "rivh": ("#7bbdd8", "#24386a"), "rivg": ("#c9b45e", "#8a6a2c"),
    "park": ("#83bf72", "#1a3a38"), "parkd": ("#65a45b", "#142e2e"), "path": ("#e6dcc4", "#3a4266"),
    "water": ("#ffffff", "#cfe0ff"), "red": ("#d8493b", "#c94435"), "redd": ("#a93428", "#8c2d27"), "pink": ("#e98f7a", "#b0605a"),
    "ink": ("#26333d", "#05091a"), "white": ("#ffffff", "#c9d6f2"), "grey": ("#8b99a3", "#5c6a90"),
    "sun": ("#ffd66b", "#eef2ff"), "sunl": ("#f3b62f", "#cdd7f5"), "sunc": ("#fff3c4", "#eef2ff"),
    "rail": ("#8d7763", "#3a3f55"), "panel": ("#2f6fa8", "#3f6fd0"), "lamp": ("#f3b62f", "#ffe39a"),
    "skin": ("#b57f5a", "#8a5d45"), "skind": ("#96643f", "#6b4433"), "hair": ("#1d2126", "#0a0d18"), "suit": ("#2f3d4a", "#141b30"), "suitd": ("#25313c", "#0e1424"),
    "scr": ("#17212b", "#0a1122"), "scr2": ("#22303c", "#15203a"), "box": ("#cf9d62", "#86643c"), "boxd": ("#b07f47", "#694c2d"),
    "bot": ("#c3d3dc", "#7f92b8"), "botd": ("#9db3c0", "#5f7198"), "botl": ("#e4eef3", "#a6b7d8"), "liq": ("#4fc3a1", "#55e0b6"),
    "wood": ("#a8744a", "#4c3730"), "woodd": ("#8a5c38", "#3a2a27"), "wall": ("#dcecf3", "#1b2748"), "walld": ("#c9dfe9", "#162040"),
    "card": ("#ffffff", "#33446f"), "cardl": ("#a9bcc7", "#566a9c"), "beam": ("#fff3c4", "#ffe39a"),
    "far": ("#c9dce6", "#1a274b"), "fard": ("#b9d0dc", "#162141"), "farw": ("#e4eff5", "#c99a4a"),
    "banner": ("#26333d", "#c9d6f2"), "bannerd": ("#151d24", "#97a8cf"), "bink": ("#ffffff", "#131c35"),
    "swan": ("#969ca3", "#737a96"), "swand": ("#5d646b", "#474d6b"), "swanl": ("#d3d8dc", "#b0b6cf"),
    "sand": ("#ecd9a8", "#5b5470"), "sandd": ("#d9c18a", "#484362"), "leaf": ("#4f9a57", "#1f4a44"), "leafd": ("#3b7d47", "#173a38"),
    "fair": ("#efcba4", "#a8836a"), "fairh": ("#c98d3a", "#7d5a33"),
    # only in some seasons
    "snow": ("#ffffff", "#93a6d6"), "bloom": ("#f4bccb", "#8d6488"), "bloomd": ("#e79db1", "#6d4a70"),
    "leafo": ("#dd8433", "#7a4a35"), "leafr": ("#c4502f", "#6b3436"), "leafy": ("#e9b949", "#8a6a3c"),
}
# what a season does to the colours of the land: (day, night), like the palette itself
SEASONS = {
    "summer": {},
    "fall": {"hillfar": ("#c6bda2", "#2a2c47"), "hillmid": ("#c09a5f", "#322b40"), "hill": ("#a98a42", "#35302f"), "hilld": ("#8a6a33", "#262231"), "hilll": ("#d3ae55", "#52433a"),
             "park": ("#b4b560", "#2c3a33"), "parkd": ("#98994f", "#222d2b")},
    "winter": {"hillfar": ("#bfd1db", "#27355d"), "hillmid": ("#d0dee6", "#30406c"), "hill": ("#e4edf2", "#3b4c7a"), "hilld": ("#94a5ae", "#1f2b4b"), "hilll": ("#ffffff", "#8396c6"),
               "park": ("#f0f5f8", "#43548a"), "parkd": ("#cfdde5", "#33436d"), "path": ("#c3d0d7", "#2b3860")},
    "spring": {"hillfar": ("#a8d1c0", "#1c3050"), "hillmid": ("#8bc597", "#193046"), "hill": ("#68b06a", "#173138"), "hilld": ("#4d9457", "#10242c"), "hilll": ("#97d688", "#2b524c"),
               "park": ("#9ad97f", "#1f4840"), "parkd": ("#7bbd67", "#183a34")},
}
NAMES = list(BASE)
IDX = {n: i for i, n in enumerate(NAMES)}
NONE = len(NAMES)  # transparent


def rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))


def shade(h, mul, to=None, f=0.0):
    c = [v * m for v, m in zip(rgb(h), mul)]
    if to:
        c = [a * (1 - f) + b * f for a, b in zip(c, rgb(to))]
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(v))) for v in c)


def lights(base):
    """Every kind of light for one set of colours."""
    def variant(src, mul, to, f, **over):
        """A palette derived from day (0) or night (1): multiply, mix, then override by name."""
        return {**{n: shade(v[src], mul, to, f) for n, v in base.items()}, **over}
    return {
        "day": {n: v[0] for n, v in base.items()},
        "night": {n: v[1] for n, v in base.items()},
        # light pages: the sun is low in the east
        "dawn": variant(0, (.98, .95, .97), "#f6d9d5", .13, air1="#fef8f6", air2="#fdece8", air3="#fbdcd6", air4="#f5c6c1",
                        puff="#f8d9d4", puffsh="#efc3be", rivh="#f0b9ae", win="#ffe2a8", sun="#ffcf70", sunl="#f5a94c"),
        # light pages: golden hour
        "gold": variant(0, (1.0, .94, .84), "#f7c98d", .14, air1="#fffaf1", air2="#fff0da", air3="#ffe2b8", air4="#ffd091",
                        puff="#ffe3bd", puffsh="#fbcd94", rivh="#ffcf87", rivg="#ffd36a", win="#ffeec2", wind="#d6c6ae", winx="#ffd98a", sun="#ffc24a", sunl="#f39a2c"),
        # light pages, sun just down or long gone: lamps on, sky still pale
        "dusk": variant(0, (.72, .72, .86), "#8f93c4", .20, air1="#f8f7fd", air2="#ebe9f8", air3="#d9d5f0", air4="#c3bde4",
                        puff="#d8d4ef", puffsh="#c0badf", win="#ffd98a", winx="#ffc25a", wind="#6f7ba6", gold="#e6a93a", goldl="#ffd073", goldd="#b57f22",
                        rivh="#9aa0d4", rivg="#f0c061", white="#f4f2fb", water="#ffffff", sun="#fff4d2", sunl="#ecdca6", sunc="#fff4d2", ink="#23273f", red="#d14c44"),
        # dark pages while Pittsburgh is awake: night with a glow on the horizon
        "glow": variant(1, (1.05, 1.02, 1.06), "#5a4a7a", .08, air1="#141a38", air2="#231f45", air3="#3d2a55", air4="#6a3d61",
                        puff="#3a2b55", puffsh="#2c2248", rivh="#5a4a86", win="#ffd27a", wind="#33406d"),
    }


PALETTES = lights(BASE)

B4 = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
FONT35 = {"W": "101101111111101", "J": "001001001101010", "Q": "010101101110011", "Z": "111001010100111", "A": "010101111101101", "B": "110101110101110", "C": "011100100100011", "D": "110101101101110", "E": "111100110100111", "F": "111100110100100",
          "G": "011100101101011", "H": "101101111101101", "I": "111010010010111", "L": "100100100100111", "M": "101111111101101", "N": "110101101101101",
          "O": "010101101101010", "P": "110101110100100", "R": "110101110101101", "S": "011100010001110", "T": "111010010010010", "U": "101101101101111",
          "V": "101101101101010", "X": "101101010101101", "Y": "101101010010010", "K": "101101110101101", "0": "111101101101111", "1": "010110010010111",
          "2": "110001010100111", "3": "110001010001110", "4": "101101111001001", "5": "111100110001110", "6": "011100111101111", "7": "111001010010010",
          "8": "111101111101111", "9": "111101111001110", "%": "101001010100101", ".": "000000000000010", " ": "000000000000000", "?": "110001010000010",
          "!": "010010010000010", "$": "011110010011110", "-": "000000111000000", "/": "001001010100100", ":": "000010000010000"}

FONT5 = {
    ':': "0 1 0 1 0",
    ' ': "00 00 00 00 00", '!': "1 1 1 0 1", '"': "101 101 000 000 000", '#': "01010 11111 01010 11111 01010", '%': "1001 0010 0100 1001 0000",
    '&': "0100 1010 0101 1010 0101", "'": "1 1 0 0 0", '(': "01 10 10 10 01", ')': "10 01 01 01 10", '*': "101 010 101 000 000",
    '+': "000 010 111 010 000", ',': "00 00 00 01 10", '-': "000 000 111 000 000", '.': "0 0 0 0 1", '/': "001 001 010 100 100",
    '0': "0110 1001 1001 1001 0110", '1': "010 110 010 010 111", '2': "1110 0001 0110 1000 1111", '3': "1110 0001 0110 0001 1110",
    '4': "1010 1010 1111 0010 0010", '5': "1111 1000 1110 0001 1110", '6': "0110 1000 1110 1001 0110", '7': "1111 0001 0010 0100 0100",
    '8': "0110 1001 0110 1001 0110", '9': "0110 1001 0111 0001 0110", ';': "0 1 0 1 1", '<': "001 010 100 010 001", '=': "000 111 000 111 000",
    '>': "100 010 001 010 100", '?': "1110 0001 0110 0000 0100", 'A': "0110 1001 1111 1001 1001", 'B': "1110 1001 1110 1001 1110",
    'C': "0111 1000 1000 1000 0111", 'D': "1110 1001 1001 1001 1110", 'E': "1111 1000 1110 1000 1111", 'F': "1111 1000 1110 1000 1000",
    'G': "0111 1000 1011 1001 0111", 'H': "1001 1001 1111 1001 1001", 'I': "1 1 1 1 1", 'J': "0011 0001 0001 1001 0110",
    'K': "1001 1010 1100 1010 1001", 'L': "1000 1000 1000 1000 1111", 'M': "10001 11011 10101 10001 10001", 'N': "1001 1101 1011 1001 1001",
    'O': "0110 1001 1001 1001 0110", 'P': "1110 1001 1110 1000 1000", 'Q': "0110 1001 1001 1010 0101", 'R': "1110 1001 1110 1010 1001",
    'S': "0111 1000 0110 0001 1110", 'T': "11111 00100 00100 00100 00100", 'U': "1001 1001 1001 1001 0110", 'V': "10001 10001 10001 01010 00100",
    'W': "10001 10001 10101 11011 10001", 'X': "1001 1001 0110 1001 1001", 'Y': "10001 01010 00100 00100 00100", 'Z': "1111 0010 0100 1000 1111",
    '{': "011 010 110 010 011", '}': "110 010 011 010 110", '~': "0000 0101 1010 0000 0000", 'é': "0010 1111 1110 1000 1111",
}


def width5(t):
    return sum(len(FONT5[c].split()[0]) + 1 for c in t) - 1


class Canvas:
    def __init__(s, w=160, h=90, bg="sky2", seed=5, ox=0):
        s.w, s.h, s.ox = w, h, ox  # ox shifts everything right, so a scene can grow to the left
        s.a = np.full((h, w), NONE if bg == CLEAR else IDX[bg])
        s.r = random.Random(seed)

    def px(s, x, y, k):
        x, y = int(x) + s.ox, int(y)
        if 0 <= x < s.w and 0 <= y < s.h:
            s.a[y, x] = NONE if k == CLEAR else IDX[k]

    def rect(s, x, y, w, h, k):
        x, y, w, h = map(int, (x, y, w, h))
        x += s.ox
        s.a[max(0, y):max(0, min(s.h, y + h)), max(0, x):max(0, min(s.w, x + w))] = NONE if k == CLEAR else IDX[k]

    def rr(s, x, y, w, h, k, r=1):
        for j in range(h):
            e = max(0, r - j, r - (h - 1 - j))
            s.rect(x + e, y + j, w - 2 * e, 1, k)

    def circ(s, cx, cy, r, k):
        for y in range(-r, r + 1):
            for x in range(-r, r + 1):
                if x * x + y * y <= r * r + r * .6:
                    s.px(cx + x, cy + y, k)

    def line(s, x0, y0, x1, y1, k, t=1):
        n = int(max(abs(x1 - x0), abs(y1 - y0))) + 1
        for i in range(n):
            x = round(x0 + (x1 - x0) * i / max(1, n - 1))
            y = round(y0 + (y1 - y0) * i / max(1, n - 1))
            for q in range(t):
                s.px(x, y + q, k)

    def dith(s, x, y, w, h, k, f):
        for yy in range(int(y), int(y + h)):
            for xx in range(int(x), int(x + w)):
                if B4[yy % 4][xx % 4] / 16 < f:
                    s.px(xx, yy, k)

    def text(s, x, y, t, k):
        for ch in t:
            for i, v in enumerate(FONT35[ch]):
                if v == "1":
                    s.px(x + i % 3, y + i // 3, k)
            x += 4

    def text5(s, x, y, t, k):
        for ch in t:
            rows = FONT5[ch].split()
            for j, r in enumerate(rows):
                for i, v in enumerate(r):
                    if v == "1":
                        s.px(x + i, y + j, k)
            x += len(rows[0]) + 1

    def bands(s, bands, end, soft=7):
        """Horizontal colour bands with an ordered dither between them."""
        for y in range(end):
            for i, (a, ca) in enumerate(bands):
                b, cb = bands[i + 1] if i + 1 < len(bands) else (end, ca)
                if a <= y < b:
                    f = max(0, (y - (b - soft)) / soft) if y >= b - soft else 0
                    for x in range(s.w):
                        s.px(x, y, cb if B4[y % 4][x % 4] / 16 < f else ca)

    def sky(s, bands, end):
        s.bands(bands, end)

    def cloud(s, x, y, big=False, k="cloud", sh="cloudsh"):
        for dx, dy, w in (CLOUD2 if big else CLOUD1):
            s.rect(x + dx, y + dy, w, 1, sh if dy >= (6 if big else 4) else k)

    def stars(s, n, h):
        for _ in range(n):
            x, y = s.r.randrange(s.w), s.r.randrange(h)
            k = NAMES[s.a[y, x]]
            if k in ("sky0", "sky1"):
                s.px(x, y, "star" if k == "sky0" else "star1")

    def water(s, y0):
        for y in range(y0, s.h):
            f = (y - y0) / (s.h - y0)
            s.rect(0, y, s.w, 1, "riv0" if f < .3 else "riv1" if f < .68 else "riv2")
        for _ in range(int((s.h - y0) * 2.2)):
            x, y = s.r.randrange(s.w), s.r.randrange(y0 + 1, s.h)
            s.rect(x, y, s.r.choice([2, 3, 5, 7]), 1, "rivh" if s.r.random() < .55 else "riv2")

    def sprite(s, x, y, rows, key):
        for j, row in enumerate(rows):
            for i, ch in enumerate(row):
                if ch in key:
                    s.px(x + i, y + j, key[ch])

    def save(s, name, palettes=("day", "night"), folder=""):
        save(s.a, name, palettes, folder)


CLOUD1 = [(6, 0, 8), (4, 1, 13), (3, 2, 17), (1, 3, 24), (0, 4, 30), (2, 5, 27)]
CLOUD2 = [(12, 0, 9), (9, 1, 15), (8, 2, 19), (4, 3, 29), (2, 4, 38), (0, 5, 46), (0, 6, 48), (3, 7, 42)]


def save(a, name, palettes=("day", "night"), folder="", book=PALETTES):
    """Write one small indexed PNG per palette. The page scales it up."""
    d = os.path.join(OUT, folder)
    os.makedirs(d, exist_ok=True)
    used = np.unique(a)
    remap = np.zeros(NONE + 1, np.uint8)
    remap[used] = np.arange(len(used))
    for p in palettes:
        im = Image.fromarray(remap[a], "P")
        flat = []
        for u in used:
            flat += list(rgb(book[p][NAMES[u]])) if u != NONE else [255, 255, 255]
        im.putpalette(flat + [0] * (768 - len(flat)))
        kw = {"transparency": int(remap[NONE])} if NONE in used else {}
        im.save(os.path.join(d, f"{name}-{p}.png"), optimize=True, bits=8 if len(used) > 16 else 4, **kw)


def pack(big, sprites, width, name, palettes, folder, css, cls, book=PALETTES):
    """One image per palette: the big picture on top, sprites in rows below, plus the CSS that finds them."""
    x = y = row = 0
    top = big.shape[0] if big is not None else 0
    spots = {}
    for n, a in sprites.items():
        h, w = a.shape
        if x + w > width:
            x, y, row = 0, y + row + 1, 0
        spots[n] = (x, top + y, w, h)
        x, row = x + w + 1, max(row, h)
    sheet = np.full((top + y + row, width), NONE)
    if big is not None:
        sheet[:top] = big
    for n, a in sprites.items():
        x, y, w, h = spots[n]
        sheet[y:y + h, x:x + w] = a
    save(sheet, name, palettes, folder, book)
    with open(os.path.join(ROOT, "_includes", css), "w") as f:
        f.write(f"/* written by _art, do not edit */\n.{cls}{{--sw:{width};--sh:{sheet.shape[0]}}}\n")
        for n, (x, y, w, h) in spots.items():
            f.write(f".{cls}-{n}{{--x:{x};--y:{y};--w:{w};--h:{h}}}\n")
    return spots
