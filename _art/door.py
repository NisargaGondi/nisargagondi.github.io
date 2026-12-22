"""The robot at the door of the locked post: the empty scene, the door that slides, and a still for when nothing can move."""
from pixels import *
from robot import P

X, Y, W, H, FLOOR = 62, 21, 40, 55, 76                                     # the doorway. assets/js/door.js knows these numbers too


def scene():
    t = Canvas(bg="wall")
    for x in range(0, 160, 20): t.rect(x, 0, 1, FLOOR, "walld")
    t.rect(0, FLOOR, 160, 14, "b0"); t.rect(0, FLOOR, 160, 1, "b0d")
    for y in range(FLOOR + 1, 88): half = 36 - abs(y - 80) * 1.6; t.dith(X + W / 2 - half, y, 2 * half, 1, "beam", .16)
    t.rect(X - 4, Y - 4, W + 8, H + 4, "b2"); t.rect(X - 4, Y - 4, W + 8, 1, "b1"); t.rect(X + W + 2, Y - 3, 2, H + 3, "b2d"); t.rect(X, Y, W, H, "scr")
    t.rect(X + W // 2 - 1, 0, 2, 5, "b2d"); t.rr(X + W // 2 - 8, 5, 16, 5, "red", 2); t.rect(X + W // 2 - 6, 5, 12, 1, "pink"); t.rect(X + W // 2 - 5, 10, 10, 2, "lamp")
    t.rr(X + W + 9, 43, 11, 16, "ink", 1); t.rect(X + W + 11, 45, 7, 3, "scr2")
    for i in range(9): t.rect(X + W + 11 + i % 3 * 3 - (i % 3 > 1), 50 + i // 3 * 3, 1 + (i % 3 == 0), 2, "grey")
    return t


def leaf():
    s = Canvas(W, H, "grey"); s.rect(0, 0, W, 1, "bot"); s.rect(0, 0, 1, H, "bot"); s.rect(W - 2, 0, 2, H, "b2"); s.rect(0, H - 3, W, 3, "b2")
    s.rect(3, 4, W - 7, 1, "b2"); s.rect(3, 4, 1, H - 11, "b2"); s.rect(3, H - 8, W - 7, 1, "botd"); s.rect(W - 5, 4, 1, H - 11, "botd")
    for x in (6, W // 2 - 1, W - 9):
        for y in (7, H - 12): s.rect(x, y, 2, 2, "b2"); s.px(x, y, "botl")
    s.rect(8, 12, 24, 10, "ink"); s.rect(7, 11, 24, 10, "white"); s.text(9, 13, "SORRY", "ink")
    x, y = W // 2 - 1, 32
    s.circ(x, y + 1, 7, "b2"); s.circ(x, y, 7, "botl"); s.circ(x, y, 5, "grey"); s.rect(x - 6, y, 13, 1, "botl"); s.rect(x, y - 6, 1, 13, "botl"); s.circ(x, y, 1, "ink")
    return s


def cap():
    s = Canvas(25, 8, CLEAR); s.rr(3, 0, 18, 4, "b2d", 1); s.rect(4, 0, 16, 1, "b2"); s.rect(4, 4, 16, 2, "ink"); s.rect(5, 6, 19, 1, "ink"); s.rect(9, 7, 14, 1, "ink")
    s.rect(13, 1, 4, 3, "gold"); s.px(14, 1, "goldl"); s.rect(14, 4, 2, 1, "goldd")
    return s


def put(t, a, x, y):
    h, w = a.shape; x0, y0 = max(0, x), max(0, y); a = a[y0 - y:90 - y, x0 - x:160 - x]; part = t.a[y0:y0 + a.shape[0], x0:x0 + a.shape[1]]; part[a != NONE] = a[a != NONE]


def bubble(t, words, cx, bottom):
    lines = words.split("\n"); w = max(map(width5, lines)) + 10; h = len(lines) * 8 + 5; x = max(1, min(t.w - 1 - w, cx - w // 2)); y = bottom - h
    t.rect(x + 1, y, w - 2, h, "ink"); t.rect(x, y + 1, w, h - 2, "ink"); t.rect(x + 1, y + 1, w - 2, h - 2, "white")
    for i, n in enumerate((7, 5, 3, 1)): t.rect(cx - n // 2, bottom + i, n, 1, "ink")
    for i, n in enumerate((5, 3, 1)): t.rect(cx - n // 2, bottom - 1 + i, n, 1, "white")
    for i, l in enumerate(lines): t.text5(x + (w - width5(l)) // 2, y + 4 + i * 8, l, "ink")


def still():
    t = scene(); put(t, leaf().a, X, Y); t.px(X + W + 17, 46, "red"); t.px(X + W + 16, 46, "red")
    x, y = 43, 82
    for n, dx, dy in (("legs0", 0, -7), ("body", 0, -24), ("head", 0, -44), ("eyes-flat", 4, -35), ("arm-down", 9, -20)): put(t, P[n], x + dx, y + dy)
    put(t, cap().a, x - 2, y - 43); put(t, P["swan-listen"], 117, y - 41); bubble(t, "PASSWORD?", x + 11, 31)
    return t


if __name__ == "__main__":
    top = scene().a; sheet = np.full((90 + 1 + H, 160), NONE); sheet[:90] = top; sheet[91:91 + H, :W] = leaf().a; c = cap().a; sheet[91:91 + c.shape[0], W + 1:W + 1 + c.shape[1]] = c
    save(sheet, "door"); still().save("door-still")
