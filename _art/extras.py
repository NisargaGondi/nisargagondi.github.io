"""The 404 scene, the site icon and the pictures shown when a page is shared. Run after the other scripts."""
import io, os, re, sys
import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
from pixels import *
from robot import KEY, HEADS, bend, rings
from tiles import bot, TILES

ART = os.path.join(ROOT, "assets", "art")


# ---------------------------------------------------------------- 404: the robot has the map upside down
def lost():
    t = Canvas(); t.sky([(0, "sky0"), (22, "sky1"), (36, "sky2"), (48, "sky3")], 64); t.stars(46, 26); t.cloud(8, 10); t.cloud(112, 6); t.cloud(70, 24)
    for x in range(160):
        h = 56 - int(5 * np.sin(x / 23 + 2) + 2 * np.sin(x / 9)); t.rect(x, h, 1, 14, "hillfar")
        h = 62 - int(3 * np.sin(x / 15)); t.rect(x, h, 1, 10, "hillmid")
    t.rect(0, 66, 160, 24, "park"); t.rect(0, 66, 160, 1, "hilll")
    for y in range(66, 90):                                   # a path that splits in two
        w = 4 + (y - 66) * .9; t.rect(96 - (y - 66) * 1.3 - w / 2, y, w, 1, "path")
        if y < 78: w = 3 + (y - 66) * .5; t.rect(82 + (78 - y) * 2.6 - w / 2, y, w, 1, "path")
    for x, y in ((8, 84), (21, 74), (139, 86), (150, 73), (124, 80), (45, 71)): t.rect(x, y, 1, 2, "parkd"); t.rect(x + 2, y, 1, 2, "parkd"); t.px(x + 1, y - 1, "parkd")
    for x, y in ((14, 80), (131, 74), (146, 82)): t.px(x, y, "white"); t.px(x + 3, y + 2, "goldl")
    # signpost
    t.rect(119, 24, 4, 58, "wood"); t.rect(122, 24, 1, 58, "woodd")
    def sign(x, y, w, s, left):
        t.rect(x, y, w, 11, "gold"); t.rect(x, y, w, 1, "goldl"); t.rect(x, y + 10, w, 1, "goldd")
        for i in range(5):
            X = x - 1 - i if left else x + w + i; t.rect(X, y + 1 + i, 1, 9 - 2 * i, "gold")
        t.text(x + (w - len(s) * 4 + 1) // 2, y + 3, s, "ink")
    sign(101, 27, 32, "404", True); sign(110, 41, 34, "HOME?", False); sign(98, 55, 30, "RIVER", True)
    # the robot, reading
    bx, by = 48, 33; bot(t, bx, by, 1)
    for x in (bx + 4, bx + 10): t.rect(x, by + 5, 3, 4, "white"); t.rect(x + 1, by + 7, 2, 2, "ink")
    t.rect(bx + 3, by + 33, 4, 6, "botd"); t.rect(bx + 12, by + 33, 4, 6, "botd"); t.rect(bx + 1, by + 39, 7, 2, "ink"); t.rect(bx + 10, by + 39, 7, 2, "ink")
    t.rect(bx + 9, by + 16, 25, 17, "white"); t.rect(bx + 17, by + 16, 1, 17, "cardl"); t.rect(bx + 25, by + 16, 1, 17, "cardl"); t.rect(bx + 9, by + 32, 25, 1, "cardl")
    t.line(bx + 12, by + 29, bx + 20, by + 20, "rivh", 2); t.line(bx + 20, by + 20, bx + 31, by + 24, "rivh", 2)
    for i in range(4): t.px(bx + 27 + i, by + 26 + i, "red"); t.px(bx + 30 - i, by + 26 + i, "red")
    t.rect(bx + 6, by + 23, 6, 4, "bot"); t.rect(bx + 30, by + 21, 5, 4, "bot")
    # the swan knows where this is
    rings(t, [146] * 4 + [145] * 4 + [144] * 8, 62); bend(t, 144, 57); t.sprite(132, 55, HEADS["shut"], KEY)
    t.rr(135, 73, 25, 12, "hilld", 4); t.circ(141, 75, 5, "hill"); t.circ(154, 76, 5, "hill"); t.circ(148, 78, 5, "hill"); t.px(139, 72, "hilll"); t.px(152, 73, "hilll"); t.px(147, 75, "hilll")
    return t


# ---------------------------------------------------------------- the icon: a rocket
ROCKET = """
.............RRR
...........gRRRD
..........gwRRRD
.........gwwwRRD
........gwwwwwG.
...RRRRgwwBBwGg.
..RRRDgwwBbbBGg.
.RRRDgwwwBbbBg..
.RRDDgwwwwBBGg..
.DDD.gwwwwGGg...
....ogwwwGGgDD..
...oOOgGGGgRRRD.
..oOYYOgggRRRDD.
.oOYYO...RRRDD..
.oOOo....DDDD...
.ooo............
"""
INKS = {"w": "botl", "G": "bot", "g": "botd", "R": "red", "D": "redd", "B": "panel", "b": "sky0", "o": "leafo", "O": "gold", "Y": "goldl"}


def icon():
    c = Canvas(16, 16, CLEAR)
    for y, row in enumerate(ROCKET.split()):
        for x, k in enumerate(row):
            if k != ".": c.px(x, y, INKS[k])
    return c


def grid(name, side="day"):
    return Image.open(os.path.join(ART, f"{name}-{side}.png")).convert("RGBA")


def font(name, size):
    """One of the site's own fonts, unpacked so Pillow can read it."""
    f = TTFont(os.path.join(ROOT, "assets", "fonts", f"{name}.woff2")); f.flavor = None
    b = io.BytesIO(); f.save(b); b.seek(0)
    return ImageFont.truetype(b, size)


def shrink(im, path, colours=64):
    im.convert("RGB").quantize(colours, dither=Image.Dither.NONE).save(path, optimize=True)


def home():
    """His name, the headline from the home page, and downtown under them."""
    css = open(os.path.join(ROOT, "_includes", "city.css")).read()
    at = {n: tuple(map(int, v)) for n, *v in re.findall(r"\.sp-(\w+)\{--x:(\d+);--y:(\d+);--w:(\d+);--h:(\d+)\}", css)}
    sheet, sky = grid("city/summer"), grid("city/sky")
    c = Image.new("RGBA", (320, 180), "white")
    for x in range(0, 320, sky.width): c.alpha_composite(sky, (x, 60))
    def put(n, x, y):
        a = at[n]; c.alpha_composite(sheet.crop((a[0], a[1], a[0] + a[2], a[1] + a[3])), (x, y))
    put("sun", 34, 80); put("cloud1", 4, 104)
    c.alpha_composite(sheet.crop((445 - 160, 0, 445 + 160, 120)), (0, 60))
    put("plane", 180, 73); put("drone", 262, 104); put("jet", 156, 146)
    c = c.resize((1280, 720), Image.NEAREST); d = ImageDraw.Draw(c)
    d.text((65, 44), "Nisarga Gondi", "#14181b", font("inria-sans-bold", 36))
    for i, s in enumerate(("I break AI agents, then", "make them harder to break.")):
        d.text((61, 90 + i * 86), s, "#14181b", font("inria-serif", 86))
    return c


if __name__ == "__main__":
    os.makedirs(os.path.join(ART, "share"), exist_ok=True)
    lost().save("lost"); icon().save("rocket", palettes=("day",))
    i = grid("rocket"); os.remove(os.path.join(ART, "rocket-day.png"))
    i.resize((64, 64), Image.NEAREST).save(os.path.join(ART, "rocket.png"), optimize=True)
    a, b, c = (i.resize((n, n), Image.NEAREST) for n in (16, 32, 48))      # for tabs with no page behind them, such as a résumé PDF
    c.save(os.path.join(ROOT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48)], append_images=[a, b])
    big = Image.new("RGBA", (180, 180), "#82c8e5"); big.alpha_composite(i.resize((128, 128), Image.NEAREST), (26, 26)); shrink(big, os.path.join(ART, "rocket-large.png"))
    # LinkedIn shows 1.91 to 1, so six of the ninety rows have to go: from the bottom, unless the joke is down there
    for n in [*TILES, "lost"]:
        top = {"openrole": 6}.get(n, 0)
        shrink(grid(n).crop((0, top, 160, top + 84)).resize((1280, 672), Image.NEAREST), os.path.join(ART, "share", f"{n}.png"))
    shrink(home().crop((0, 24, 1280, 696)), os.path.join(ART, "share", "home.png"), 128)
    print("drew the 404 scene, the icon and", len(TILES) + 2, "share pictures")
