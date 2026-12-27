"""Redrawn birds, sea life, bugs and reptiles for the AniCraft documents."""

import math

from anicraft_kit import (
    FRAMES, act, art, beak, bird, bird_feet, blush, dark, ell, eyes, feet, flat, flick,
    grin, head, hull, line, lite, mouth, plume, sway, tube, wings,
)
from lottie_kit import group, transform

INK = "#33303c"


# ---- birds ------------------------------------------------------------------- #

def comb(c="#e83e45", y=-88, n=3, r=34):
    return [act([ell(r, r * 1.2, ((i - (n - 1) / 2.0) * r * .72, -abs(i - (n - 1) / 2.0) * -8), c,
                     "lobe", shine=False) for i in range(n)], (0, y), "comb",
                r=flick(0, 9, 26))]


def wattle(y=44, c="#e83e45"):
    return [sway([ell(20, 32, (s * 9, 12), c, "lobe", shine=False) for s in (-1, 1)], (0, y), "wattle", 9, 22)]


@art
def hen():
    c = "#f4a94e"
    egg = act([ell(46, 56, (0, 0), "#fff6e6", "egg", rim=4)], (92, 92), "egg", r=flick(10, 14, 60))
    peck = sway([hull([(0, 14), (-26, -30), (-10, -56), (16, -40), (26, -58), (44, -20), (24, 20)],
                      dark(c, .16), "tail")], (-70, 20), "tail", 7, 30, 0, -46)
    return [egg] + wattle(34) + bird(c, "#ffe2b0", dark(c, .12), crest=comb(), back=[peck], size=(184, 186))


@art
def rooster():
    c = "#fdf1dc"
    feathers = [sway([hull([(-10, 8), (-24, -60), (-64, -104), (-20, -98), (16, -60), (16, 8)], col, "feather", 4)],
                     (72, 40), "tail", 8, 30, i * .1, 22 + i * 26)
                for i, col in enumerate(("#1f8a70", "#2b6cb0", "#8e44ad", "#d9443c"))]
    ruff = [hull([(-62, 20), (0, 44), (62, 20), (72, 52), (36, 44), (24, 70), (0, 54), (-24, 70), (-36, 44),
                  (-72, 52)], "#e8883a", "ruff", 4, 0.12)]
    return wattle(16) + bird(c, None, "#c9572e", "#1f8a70", crest=comb(n=4, y=-94, r=36), back=feathers,
                             marks=ruff, size=(168, 196))


@art
def kiwi():
    c = "#9a6a4a"
    bill = act([line([(0, 0), (30, 26), (44, 66)], "#f3d9a8", 11, "bill"),
                line([(0, 0), (30, 26), (44, 66)], "#b38a58", 17, "rim")], (10, -14), "bill",
               r=[(0, 0), (24, 0), (29, 16), (34, -2), (39, 16), (44, -2), (50, 0), (FRAMES, 0)])
    tufts = [line([(x, y), (x + 5, y + 14)], dark(c, .2), 5, "down") for x, y in
             [(-54, 30), (-28, 48), (0, 38), (30, 52), (54, 32), (-14, 70), (18, 74), (-44, 62)]]
    return [bill] + eyes(34, -40, 24, 26) + blush(58, -12, w=22, h=13) + tufts + \
        [ell(130, 104, (0, -36), c, "head", rim=0), ell(176, 160, (0, 24), c, "body")] + \
        plume(0, -84, c, 3, 11, 28, 34) + bird_feet("#e8b46a", 34, 116)


@art
def kookaburra():
    c, w = "#8a6a52", "#fbf1e2"
    mask = [flat(60, 24, (s * 58, -30), "#5a4234", "eye stripe", s * 10) for s in (-1, 1)]
    cap = [hull([(-58, -62), (0, -98), (58, -62), (34, -58), (0, -66), (-34, -58)], c, "cap", 0)]
    bars = [sway([flat(44, 9, (0, y), "#5a4234", "bar") for y in (34, 52)] +
                 [hull([(-18, 0), (18, 0), (26, 72), (-26, 72)], "#c98f5a", "tail")], (0, 78), "tail", 8, 30)]
    return bird(w, "#ffffff", c, "#4fb0e0", beak(6, 84, 44, "#59505a"), dict(dx=40, y=-34), marks=mask + cap,
                crest=plume(0, -86, c, 4, 13, 34, 22), back=bars, legs="#a88a6a", size=(170, 184), cheeks=False)


@art
def nightingale():
    c = "#b98560"
    note = [act([line([(8, 0), (8, -34), (24, -26)], "#ffd86b", 6, "stem", corners=(1,)),
                 flat(20, 15, (0, 2), "#ffd86b", "note", -18)], (x, y), "song",
                p=[(0, 0, 14), (a, 0, 14), (a + 22, 12, -30), (a + 34, 4, -44), (FRAMES, 0, 14)],
                s=[(0, 0, 0), (a, 0, 0), (a + 10, 100, 100), (a + 24, 100, 100), (a + 34, 0, 0), (FRAMES, 0, 0)])
            for x, y, a in ((92, -40, 24), (112, -4, 40))]
    t = sway([hull([(-14, 0), (14, 0), (22, 74), (0, 84), (-22, 74)], "#a8593a", "tail")], (-46, 62), "tail", 9, 22,
             0, 42)
    return note + bird(c, "#f6e6d0", dark(c, .14), None, beak(2, 32, 26, "#f0b04a"), dict(dx=34, y=-32),
                       crest=plume(0, -80, c, 3, 11, 26, 30), back=[t], legs="#d99a6a", size=(166, 170))


@art
def woodpecker():
    k, r = INK, "#ea3f42"
    marks = [hull([(s * 20, -4), (s * 66, -22), (s * 74, 10), (s * 44, 30)], "#ffffff", "cheek stripe", 0)
             for s in (-1, 1)]
    peck = [(0, 0, 0), (24, 0, 0), (27, 0, 16), (30, 0, 0), (33, 0, 16), (36, 0, 0), (39, 0, 16), (42, 0, 0),
            (60, 0, 0), (63, 0, 16), (66, 0, 0), (69, 0, 16), (72, 0, 0), (FRAMES, 0, 0)]
    bill = hull([(-14, -6), (14, -6), (4, 44), (-4, 44)], "#f5c264", "bill", 4, 0.06)
    top = act([group([bill], transform(pos=(0, 4)), name="bill")] + eyes(36, -30, 30, 34) + marks +
              [ell(148, 132, (0, -18), k, "head")] + plume(0, -76, r, 4, 20, 52, 24), (0, -16), "head", p=peck)
    chips = [act([hull([(-7, -4), (6, -6), (4, 6)], "#d9a15a", "chip", 0, .05)], (0, 40), "chip",
                 p=[(0, 0, 0), (27, 0, 0), (38, dx, dy), (48, dx * 1.4, 40), (FRAMES, 0, 0)],
                 s=[(0, 0, 0), (26, 0, 0), (28, 130, 130), (44, 130, 130), (50, 0, 0), (FRAMES, 0, 0)])
             for dx, dy in ((-60, -14), (64, -20), (40, -46))]
    spots = [flat(13, 9, (s * x, y), "#ffffff", "wing dot") for s in (-1, 1) for x, y in ((62, 54), (58, 76))]
    return chips + [top] + spots + wings(k, None, 64, 30, 40, 82) + \
        [ell(86, 92, (0, 70), "#fbf1e6", "belly", rim=0), ell(138, 144, (0, 56), k, "body")] + \
        bird_feet("#c9b79a", 24, 134)


@art
def parrot():
    g = "#3cb86a"
    bill = act([hull([(-26, -16), (0, -28), (26, -16), (24, 12), (6, 38), (-10, 14)], "#ffb43a", "upper", 5),
                ], (0, 8), "beak", r=flick(0, 10, 26))
    t = [sway([hull([(-13, 0), (13, 0), (15, 80), (0, 100), (-15, 80)], col, "feather", 4)], (0, 70), "tail", 6, 30,
              i * .12, (i - 1) * 17) for i, col in enumerate(("#ef4f4a", "#2f8fe0", "#ffcf3f"))]
    marks = [flat(64, 70, (s * 38, -26), "#fff6e6", "face patch") for s in (-1, 1)]
    return bird(g, "#ffd95a", "#2f8fe0", "#ef4f4a", bill, dict(dx=36, y=-28, iris="#c97a1e"), marks=marks,
                crest=plume(0, -88, "#ef4f4a", 4, 18, 50, 26), back=t, legs="#9aa0ab")


@art
def peacock():
    b = "#1d6fd1"
    fan = []
    for i in range(11):
        a = (i - 5) * 19
        fan.append(sway([flat(15, 17, (0, -146), "#153a8a", "eye core"), flat(28, 32, (0, -146), "#33c7d9", "eye mid"),
                         ell(44, 54, (0, -144), "#ffd24a", "eye spot", rim=0, shine=False),
                         hull([(-9, 0), (-28, -130), (0, -182), (28, -130), (9, 0)], "#1fa874" if i % 2 else "#178a66",
                              "feather", 4)], (0, 60), "fan", 3.5, 45, abs(i - 5) * .04, a))
    order = sorted(range(11), key=lambda i: abs(i - 5))
    crown = [sway([flat(13, 13, (0, -36), "#33c7d9", "bead"), line([(0, 0), (0, -32)], "#8fd3ff", 4, "stem")],
                  (x, -78), "crown", 8, 30, .1 * k, x * 1.2) for k, x in enumerate((-16, 0, 16))]
    return [beak(-14, 34, 26)] + eyes(32, -40, 28, 32) + blush(54, -14, w=20, h=12) + \
        [ell(128, 112, (0, -28), b, "head")] + crown + \
        [ell(66, 84, (0, 70), "#4fb4f0", "belly", rim=0), ell(118, 140, (0, 50), b, "body")] + \
        bird_feet("#c9a06a", 24, 130) + [fan[i] for i in order]


@art
def pelican():
    c = "#f6f3ee"
    pouch = act([hull([(-66, 0), (66, 0), (52, 40), (0, 66), (-52, 40)], "#ffb35a", "pouch")], (0, 14), "pouch",
                s=[(0, 100, 80), (24, 100, 80), (34, 106, 124), (46, 98, 92), (56, 104, 116), (68, 100, 80),
                   (FRAMES, 100, 80)])
    fish = act([flat(6, 6, (12, -8), INK, "eye"), hull([(-26, 0), (4, -15), (26, 0), (4, 15)], "#6fc3e8", "fish", 3),
                hull([(-24, 0), (-44, -14), (-44, 14)], "#6fc3e8", "tail", 3, .05)], (6, 10), "fish",
               p=[(0, 0, 14), (24, 0, 14), (34, 0, -8), (56, 0, -8), (68, 0, 14), (FRAMES, 0, 14)], r=flick(0, 14, 36))
    top = hull([(-74, 4), (-40, -16), (0, -22), (40, -16), (74, 4), (0, 16)], "#ff9f3a", "upper bill")
    return [top, pouch, fish] + eyes(32, -44, 30, 34) + [ell(134, 118, (0, -34), c, "head")] + \
        plume(0, -88, "#ffe2a8", 3, 13, 34, 30) + wings("#dfe3ea", "#6b7280", 70, 44, 46, 86) + \
        [ell(158, 138, (0, 72), c, "body")] + bird_feet("#ff9f3a", 30, 144)


@art
def penguin():
    k, w = "#3a4560", "#fdfdfb"
    face = [ell(76, 82, (s * 32, -24), w, "face", rim=0, shine=False) for s in (-1, 1)]
    scarf = [line([(-60, 26), (0, 46), (60, 26)], "#ef4f5f", 20, "scarf"),
             sway([hull([(-11, 0), (11, 0), (14, 48), (-10, 50)], "#d93a4c", "scarf end", 3, .1)], (40, 36),
                  "scarf end", 10, 30)]
    return bird(k, None, k, None, beak(2, 36, 28, "#ffa62b"), dict(dx=32, y=-30), face=scarf,
                marks=face + [ell(118, 112, (0, 42), w, "belly", rim=0)], legs="#ffa62b", size=(172, 204))


@art
def puffin():
    k, w = "#353b52", "#fdfcf8"
    bill = act([line([(-14, -16), (-14, 16)], "#ffd45a", 6, "band"), line([(12, -20), (12, 16)], "#3f6fb5", 8, "band"),
                hull([(-34, -8), (0, -30), (34, -8), (24, 18), (0, 36), (-24, 18)], "#f4582f", "bill")], (0, 12),
               "bill", r=flick(0, 8, 28))
    face = [ell(76, 84, (s * 32, -26), w, "face", rim=0, shine=False) for s in (-1, 1)] + \
           [ell(112, 98, (0, 50), w, "belly", rim=0)]
    return bird(k, None, k, None, bill, dict(dx=34, y=-34), marks=face, legs="#f4782f", size=(172, 200), cheeks=False)


@art
def seagull():
    c = "#ffffff"
    t = sway([hull([(-16, 0), (16, 0), (26, 58), (-26, 58)], "#dfe5ee", "tail")], (-52, 60), "tail", 8, 30, 0, 48)
    return bird(c, None, "#b9c3d3", "#3e4656", beak(4, 44, 30, "#ffbe3d"), dict(dx=36, y=-32),
                face=[flat(10, 8, (0, 20), "#e5484d", "bill spot")], back=[t], legs="#ffa62b", size=(170, 178))


@art
def swan():
    c = "#ffffff"
    top = [hull([(-20, -4), (0, -14), (20, -4), (0, 32)], "#ff9a3c", "bill", 4, .14), flat(26, 16, (0, -8), INK, "knob")]
    top = [group(top, transform(pos=(0, 14)), name="bill")] + eyes(28, -14, 26, 30) + blush(48, 8, w=18, h=11) + \
        [ell(112, 98, (0, 0), c, "head")]
    wing = [act([hull([(0, 10), (s * 34, -46), (s * 84, -50), (s * 78, -10), (s * 86, 14), (s * 54, 44), (s * 10, 40)],
                      "#eaf0f8", "wing")], (s * 34, 74), "wing",
                r=[(0, 0), (22, 0), (30, -s * 24), (38, 0), (46, -s * 24), (56, 0), (FRAMES, 0)]) for s in (-1, 1)]
    water = [act([line([(-128, 0), (-86, 8), (-44, 0), (0, 8), (44, 0), (86, 8), (128, 0)], "#6cc7ef", 9, "ripple")],
                 (0, 132 + 14 * i), "water", p=[(0, 0, 0), (45, 10 - 20 * i, 0), (FRAMES, 0, 0)]) for i in (0, 1)]
    return water + [head(top, (0, -78), 6)] + wing + [tube([(0, 70), (14, 22), (0, -50)], c, 40, "neck", 5),
                                                   ell(190, 104, (0, 90), c, "body")]


@art
def toucan():
    k = "#33323f"
    bill = act([flat(70, 12, (48, -16), "#ffffff", "shine", 8, 40), flat(30, 34, (116, 10), "#2f2d38", "bill tip", 24),
                hull([(-4, -20), (50, -36), (112, -18), (130, 22), (106, 28), (56, 20), (-2, 24)], "#ffa52e", "bill"),
                hull([(0, 14), (56, 22), (104, 28), (54, 42), (2, 32)], "#e8542f", "lower bill", 4)], (6, 14), "bill",
               r=flick(0, 9, 26))
    bib = [ell(110, 92, (0, -4), "#fff7e2", "bib", rim=0), flat(70, 18, (0, 44), "#ef4f4a", "band")]
    t = sway([hull([(-15, 0), (15, 0), (18, 74), (-18, 74)], k, "tail")], (-44, 74), "tail", 8, 30, 0, 30)
    return [bill] + eyes(34, -46, 30, 34, "#2f6fb0") + bib + wings(dark(k, .1), None, 74, 14, 44, 92) + \
        [ell(176, 196, (0, 0), k, "body")] + bird_feet("#5fa8d9", 28, 112) + [t]


@art
def turkey():
    b = "#8a4f32"
    cols = ("#d9572e", "#f0a23a", "#a83e2c")
    fan = [sway([flat(24, 14, (0, -148), "#fff1d6", "feather tip"),
                 hull([(-10, 0), (-27, -118), (0, -164), (27, -118), (10, 0)], cols[i % 3], "feather", 4)],
                (0, 44), "fan", 3.5, 45, abs(i - 4) * .05, (i - 4) * 23) for i in range(9)]
    order = sorted(range(9), key=lambda i: abs(i - 4))
    snood = sway([ell(17, 48, (0, 18), "#ef4f4a", "snood", shine=False)], (12, 2), "snood", 15, 22)
    return [snood, beak(-4, 34, 26)] + eyes(32, -34, 28, 32) + wattle(18) + \
        [ell(122, 108, (0, -24), "#c98a66", "head")] + wings(dark(b, .15), "#f0a23a", 66, 32, 44, 82) + \
        [ell(90, 80, (0, 74), "#c98a5a", "belly", rim=0), ell(156, 142, (0, 56), b, "body")] + \
        bird_feet("#f0a23a", 28, 134) + [fan[i] for i in order]


@art
def ostrich():
    c, k = "#f3b9a8", "#4a4452"
    top = [beak(16, 50, 28, "#f59a4a")] + eyes(32, -14, 32, 38) + blush(54, 14, w=20, h=12) + \
          [ell(118, 100, (0, 0), c, "head")] + plume(0, -46, k, 3, 10, 26, 34)
    bodyp = [sway([ell(54, 48, (0, 0), "#ffffff", "plume", shine=False)], (s * 78, 74), "plume", 8, 30,
                  .5 if s < 0 else 0) for s in (-1, 1)]
    legs = [tube([(s * 26, 118), (s * 30, 162)], c, 13, "leg") for s in (-1, 1)] + \
           [ell(42, 18, (s * 36, 170), c, "foot", shine=False) for s in (-1, 1)]
    neck = act(top + [tube([(0, 30), (-8, 80), (0, 132)], c, 26, "neck", 5)], (0, -108), "head",
               p=[(0, 0, 0), (24, 0, 0), (31, 0, 22), (38, 0, 0), (45, 0, 22), (54, 0, 0), (FRAMES, 0, 0)])
    return bodyp + [ell(150, 104, (0, 78), k, "body"), neck] + legs


@art
def vulture():
    c, p = "#5b4d5c", "#f0a59a"
    ruff = [sway([ell(40, 36, (0, 0), "#fbf3ea", "ruff", rim=4, shine=False)], (x, 36 - abs(x) * .14), "ruff", 5, 30,
                 i * .12) for i, x in enumerate((-60, -30, 0, 30, 60))]
    hook = act([hull([(-20, -14), (0, -24), (20, -14), (16, 12), (4, 34), (-6, 12)], "#ffc05a", "hook")], (0, 6), "beak",
               r=flick(0, 9, 30))
    brow = [line([(s * 12, -50), (s * 54, -62)], c, 10, "brow") for s in (-1, 1)]
    return [hook] + brow + eyes(32, -28, 28, 32, "#c98a1e") + [ell(128, 118, (0, -26), p, "head")] + \
        plume(0, -80, c, 3, 9, 24, 40) + ruff[::-1] + wings(dark(c, .18), "#3e3444", 78, 32, 54, 100, 16) + \
        [ell(94, 80, (0, 80), lite(c, .22), "belly", rim=0), ell(172, 146, (0, 62), c, "body")] + \
        bird_feet("#e8b46a", 30, 142)


@art
def hummingbird():
    g = "#19b38f"
    bill = line([(0, 0), (50, 10), (92, 8)], "#ffcf6a", 9, "bill")
    wing = [sway([hull([(0, 0), (s * 40, -52), (s * 112, -66), (s * 104, -26), (s * 48, 12)], "#a8f0e2", "wing", 4)],
                 (s * 52, 8), "wing", 28, 6, 0 if s > 0 else .5, s * 4) for s in (-1, 1)]
    flower = sway([flat(22, 22, (0, 0), "#ffd24a", "centre")] +
                  [ell(32, 26, (22 * math.cos(a), 22 * math.sin(a)), "#ff6fa3", "petal", math.degrees(a), 3, False)
                   for a in [k * 2 * math.pi / 5 for k in range(5)]] +
                  [line([(0, 10), (6, 46), (0, 76)], "#4f9d4a", 7, "stem")], (112, 10), "flower", 5, 45)
    t = sway([hull([(-12, 0), (12, 0), (26, 66), (0, 50), (-26, 66)], "#0f8a78", "tail")], (0, 84), "tail", 11, 30)
    sip = act([bill] + eyes(30, -34, 28, 32) + blush(50, -8, w=18, h=11) +
              [ell(78, 38, (0, 18), "#e8386d", "throat", rim=0), ell(118, 108, (0, -24), g, "head")], (0, 0), "head",
              r=[(0, 0), (24, 0), (32, 6), (40, -2), (48, 6), (58, 0), (FRAMES, 0)])
    return [flower, sip] + wing + [ell(56, 72, (0, 50), "#f1fff9", "belly", rim=0), ell(98, 122, (0, 40), g, "body"), t]


# ---- sea --------------------------------------------------------------------- #

def bubbles(x=96, y=-30, n=3, c="#a8e3ff"):
    out = []
    for i in range(n):
        a = 20 + i * 13
        out.append(act([flat(5, 5, (-3, -3), "#ffffff", "glint"), flat(17 - i * 3, 17 - i * 3, (0, 0), c, "bubble", 0, 65)],
                       (x + i * 9 * (-1) ** i, y), "bubble",
                       p=[(0, 0, 0), (a, 0, 0), (a + 34, 8, -72), (FRAMES, 0, 0)],
                       s=[(0, 0, 0), (a, 0, 0), (a + 8, 100, 100), (a + 28, 110, 110), (a + 34, 0, 0), (FRAMES, 0, 0)]))
    return out


def fluke(c, x=-104, y=0, amp=13, w=62, h=78):
    return sway([hull([(14, -13), (-28, -15), (-w, -h), (-w + 12, 0), (-w, h * .72), (-28, 15), (14, 13)], c, "fluke")],
                (x, y), "tail", amp, 30)


def whale_body(c, belly):
    return [hull([(-108, -2), (-70, 24), (0, 50), (84, 40), (112, 14), (60, 78), (-20, 80), (-80, 40)], belly, "belly", 0),
            hull([(-122, -6), (-72, -44), (6, -82), (92, -62), (126, 0), (96, 60), (10, 84), (-70, 48)], c, "body")]


def fin(c, x=6, y=50, amp=16):
    return sway([hull([(-16, 0), (18, 0), (10, 46), (-34, 62)], c, "fin")], (x, y), "fin", amp, 30, .25, 8)


def sea_eyes(x=52, y=-14, dx=28, **k):
    return [group(eyes(dx, 0, 28, 32, **k), transform(pos=(x, y)), name="eyes")]


@art
def whale():
    c = "#4aa3ea"
    spout = act([sway([line([(0, 0), (s * 12, -34), (s * 40, -40), (s * 46, -18)], "#bfeaff", 11, "water")], (0, 0),
                      "spray", 5, 15, .5 if s < 0 else 0) for s in (-1, 1)] +
                [line([(0, 0), (0, -48)], "#e4f7ff", 10, "jet")], (4, -84), "spout",
                s=[(0, 60, 0), (22, 60, 0), (32, 110, 120), (52, 96, 96), (64, 60, 0), (FRAMES, 60, 0)])
    grooves = [line([(x, 50), (x - 8, 74)], "#a9cbe4", 4, "groove") for x in (-14, 12, 38)]
    smile = [group([mouth(0, 34, 11, "#2a5f94", 5)], transform(pos=(56, 24)), name="smile")]
    return sea_eyes() + smile + [flat(24, 14, (98, 14), "#ff8fa3", "cheek", 0, 55)] + \
        [fin(dark(c, .1))] + grooves + whale_body(c, "#eaf7ff") + [fluke(c), spout]


@art
def orca():
    c, w = "#3a4256", "#fbfdff"
    marks = [flat(44, 26, (4, -40), w, "eye patch", -20), flat(48, 20, (-54, -16), "#8e9bb3", "saddle", -28)]
    dors = sway([hull([(-22, 8), (-20, -44), (-34, -84), (12, -46), (28, 8)], c, "dorsal")], (-6, -72), "dorsal", 5, 30)
    smile = [group([mouth(0, 34, 11, "#20263a", 5)], transform(pos=(56, 26)), name="smile")]
    return sea_eyes() + smile + [fin(c)] + marks + whale_body(c, w) + [dors, fluke(c)] + bubbles(118, -30)


@art
def narwhal():
    c = "#8fb4d9"
    tusk = [act([line([(x, y - 5), (x + 9, y + 7)], "#d9b98a", 4, "twist") for x, y in ((14, -20), (24, -42), (33, -64))] +
                [hull([(-10, 6), (44, -104), (12, 12)], "#fff3d6", "tusk", 4, .03, (0, 1, 2))], (72, -62), "tusk",
                r=flick(0, 9, 28))]
    spots = [flat(w, w * .7, (x, y), "#6f93bd", "spot") for x, y, w in ((-62, -18, 16), (-34, -42, 18), (-8, -56, 13), (-30, -12, 12))]
    smile = [group([mouth(0, 30, 10, "#4a6a94", 5)], transform(pos=(56, 24)), name="smile")]
    return tusk + sea_eyes() + smile + [flat(24, 14, (98, 14), "#ff8fa3", "cheek", 0, 55), fin(dark(c, .1))] + spots + \
        whale_body(c, "#f1f8ff") + [fluke(c)] + bubbles(-60, -60)


@art
def shark():
    c = "#7f97ae"
    jaw = act([hull([(x - 8, 0), (x + 8, 0), (x, 14)], "#ffffff", "tooth", 0, .03) for x in (-26, -9, 9, 26)] +
              [hull([(-40, 0), (40, 0), (24, 25), (-24, 25)], "#7a2f3f", "mouth", 4)], (52, 24), "mouth",
              s=[(0, 100, 72), (26, 100, 72), (33, 106, 130), (39, 98, 60), (45, 106, 130), (54, 100, 72), (FRAMES, 100, 72)])
    dors = sway([hull([(-30, 10), (-16, -42), (-30, -78), (22, -40), (34, 10)], c, "dorsal")], (-6, -70), "dorsal", 5, 30)
    gills = [line([(x, -10), (x - 6, 16)], dark(c, .35), 5, "gill") for x in (-34, -20, -6)]
    return sea_eyes(y=-20) + [jaw, fin(c, -12, 48)] + gills + whale_body(c, "#f3f7fa") + [dors, fluke(c, amp=17)] + \
        bubbles(116, -30)


@art
def swordfish():
    c = "#3f78b8"
    sword = act([hull([(0, -13), (128, -3), (128, 3), (0, 13)], "#dbe9f7", "sword", 4, .03)], (112, 0), "sword",
                r=flick(0, 9, 28))
    sail = sway([hull([(-66, 14), (-74, -36), (-26, -62), (14, -92), (28, 10)], "#6a4fc0", "sail")] , (-8, -56), "sail", 5, 22)
    stripes = [line([(x, -46 + abs(x) * .12), (x - 4, 10)], "#6fb2e8", 6, "stripe") for x in (-56, -34, -12)]
    smile = [group([mouth(0, 28, 9, "#1f4070", 5)], transform(pos=(62, 22)), name="smile")]
    b = [hull([(-108, 0), (-60, 16), (10, 32), (96, 14), (50, 52), (-20, 52), (-76, 24)], "#eaf4ff", "belly", 0),
         hull([(-122, 0), (-66, -38), (10, -62), (86, -44), (124, 0), (86, 42), (10, 58), (-66, 34)], c, "body")]
    return [sword] + sea_eyes(54, -12, 26) + smile + [fin(dark(c, .1), 0, 34)] + stripes + b + \
        [sail, fluke(c, -110, 0, 19, 50, 74)]


@art
def seahorse():
    c, d = "#ffc342", "#f28f2b"
    curl = [(8, 74), (22, 112), (6, 146), (-28, 146), (-36, 118), (-16, 110), (-10, 126)]
    ridges = [line([(-18, y), (20, y + 3)], d, 5, "ridge") for y in (28, 46, 64, 82)]
    fin_ = sway([hull([(0, -22), (-38, -30), (-48, 2), (-34, 28), (0, 22)], "#ff9f6b", "fin", 4)], (-34, 42), "fin", 16, 10)
    crown = [hull([(-24, 6), (-30, -26), (-12, -10), (0, -38), (12, -10), (30, -26), (24, 6)], d, "crown", 4, .06)]
    snout = act([flat(9, 12, (48, 0), dark(d, .3), "mouth"), tube([(0, 0), (42, 0)], c, 25, "snout")], (24, 12), "snout",
                s=[(0, 100, 100), (28, 100, 100), (35, 114, 92), (42, 100, 100), (FRAMES, 100, 100)])
    top = [snout] + eyes(28, -18, 28, 32) + blush(44, 10, w=20, h=12)[:1] + [ell(112, 100, (0, 0), c, "head")] + \
          [group(crown, transform(pos=(0, -46)), name="crown")]
    return [head(top, (0, -52), 6)] + ridges + [ell(84, 116, (0, 44), c, "belly", rim=5)] + \
        [sway([tube([(x - 8, y - 74) for x, y in curl], c, 21, "tail", 5)], (8, 86), "tail", 9, 45), fin_] + \
        bubbles(78, -74)


@art
def jellyfish():
    c = "#b67be6"
    arms_ = [sway([line([(0, 0), (-9, 30), (9, 62), (-5, 96)], "#f0c7ff" if i % 2 else "#d49cf5", 10 if i % 2 else 13,
                        "tentacle")], (x, 28), "tentacle", 11, 45, i * .11) for i, x in enumerate((-66, -40, -14, 14, 40, 66))]
    bell = act([mouth(26, 34, 11, "#6b3f94")] + eyes(38, -10) + blush(66, 16) +
               [flat(w, w * .7, (x, y), "#e3bcff", "spot", 0, 80) for x, y, w in ((-44, -62, 22), (0, -76, 26), (44, -62, 22))] +
               [sway([ell(42, 30, (x, 44), "#d9a8f7", "frill", shine=False)], (0, 0), "frill", 2, 30, k * .15)
                for k, x in enumerate((-72, -36, 0, 36, 72))] +
               [hull([(-100, 40), (-94, -30), (-52, -88), (0, -102), (52, -88), (94, -30), (100, 40), (0, 52)], c, "bell")],
               (0, -20), "bell", s=[(0, 100, 100), (22, 107, 93), (34, 93, 108), (45, 100, 100), (67, 107, 93),
                                    (79, 93, 108), (FRAMES, 100, 100)])
    return [bell] + arms_ + bubbles(100, -64)


@art
def stingray():
    c = "#7aa0c4"
    disc = act([hull([(0, -84), (52, -56), (130, 6), (72, 40), (0, 66), (-72, 40), (-130, 6), (-52, -56)], c, "disc")],
               (0, 0), "wings", s=[(0, 100, 100), (22, 92, 106), (45, 104, 97), (67, 92, 106), (FRAMES, 100, 100)])
    spots = [flat(w, w * .75, (x, y), "#cfe6fa", "spot") for x, y, w in
             ((-76, -2, 18), (76, -2, 18), (-58, 22, 12), (58, 22, 12), (-92, 12, 9), (92, 12, 9))]
    t = sway([hull([(-7, 82), (7, 82), (0, 106)], "#fff3d6", "barb", 3, .05), tube([(0, 0), (8, 40), (0, 90)], c, 12, "tail")],
             (0, 58), "tail", 15, 45)
    return [mouth(24, 42, 13, "#3f5f84")] + eyes(36, -20) + blush(62, 14) + spots + [disc, t] + bubbles(84, -52)


@art
def starfish():
    c = "#ff8a4c"
    def ray(r1, r2):
        return [((r1 if i % 2 == 0 else r2) * math.sin(math.pi * i / 5), -(r1 if i % 2 == 0 else r2) * math.cos(math.pi * i / 5))
                for i in range(10)]
    dots = [flat(w, w, (r * math.sin(a), -r * math.cos(a)), "#ffd0a0", "dot") for k in range(5)
            for a in [2 * math.pi * k / 5] for r, w in ((74, 15), (95, 11), (112, 8))]
    face = [grin(24, 40, 17, "#8a3a22")] + eyes(28, -10, 28, 32) + blush(48, 16, w=22, h=13)
    dance = sway(dots + [hull(ray(140, 68), c, "star", 6, .16)], (0, 0), "star", 9, 45)
    return face + [dance] + bubbles(104, -78)


@art
def shrimp():
    c, d = "#ff9d85", "#ef6f5a"
    feel = [sway([line([(0, 0), (s * 28, -54), (s * 74, -84)], d, 5, "feeler")], (s * 22, -72), "feeler", 9, 30,
                 .5 if s < 0 else 0) for s in (-1, 1)]
    pts = [(0, 40, 104), (22, 78, 90), (52, 102, 72), (84, 106, 54)]
    seg = [ell(w, w * .72, (x, y), c if i % 2 else lite(c, .18), "segment") for i, (x, y, w) in enumerate(pts)]
    t = sway([hull([(0, -10), (40, -40), (50, -8), (54, 18), (30, 24), (0, 10)], d, "fan")], (106, 98), "tail", 18, 22)
    legs = [sway([line([(0, 0), (-7, 26)], d, 7, "leg")], (x, 92 + abs(x) * .5), "leg", 16, 18, i * .2)
            for i, x in enumerate((-18, 4, 26, 48))]
    top = [mouth(24, 32, 11, "#a83e30")] + eyes(34, -16) + blush(56, 14, w=22, h=13) + [ell(148, 126, (0, 0), c, "head")]
    return [head(top, (-10, -22))] + seg + [t] + legs + [group(feel, transform(pos=(-10, -6)), name="feelers")] + bubbles(-90, -50)


@art
def lobster():
    c, d = "#e8463a", "#c2332c"
    claw = []
    for s in (-1, 1):
        thumb = act([hull([(0, 4), (-s * 20, -26), (-s * 12, -58), (s * 4, -30)], d, "thumb")], (-s * 8, -36), "thumb",
                    r=[(0, 0), (24, 0), (29, -s * 28), (33, 0), (38, -s * 28), (43, 0), (62, 0), (67, -s * 28), (72, 0), (FRAMES, 0)])
        claw.append(sway([hull([(-s * 14, -26), (s * 20, -36), (s * 40, -74), (s * 20, -112), (0, -92), (s * 6, -62),
                                (-s * 10, -46)], c, "claw"), thumb, tube([(0, 14), (0, -34)], c, 22, "arm")],
                         (s * 84, 22), "claw", 7, 45, .5 if s < 0 else 0, s * 20))
    feel = [sway([line([(0, 0), (s * 20, -50), (s * 62, -78)], d, 5, "feeler")], (s * 20, -78), "feeler", 8, 30) for s in (-1, 1)]
    legs = [sway([line([(0, 0), (s * 32, 9), (s * 44, 26)], d, 9, "leg")], (s * 50, y), "leg", 9, 22, k * .2)
            for s in (-1, 1) for k, y in enumerate((50, 72, 94))]
    seg = [ell(w, 34, (0, y), c if i % 2 else lite(c, .12), "segment") for i, (w, y) in enumerate(((112, 62), (98, 86), (80, 108)))]
    fan = sway([ell(34, 52, (x, 22), d, "fan", -x * .9, shine=False) for x in (0, -26, 26)], (0, 120), "tail", 8, 30)
    return [mouth(22, 40, 13, "#7a1f1c")] + eyes(36, -24) + blush(62, 10, "#ffb0a0") + [ell(146, 146, (0, -14), c, "head")] + \
        claw + seg + [fan] + legs + feel


@art
def turtle():
    s_, g = "#3f9a5a", "#a6d96b"
    plates = [hull([(18 * 1.1 * math.cos(a) + x, 17 * math.sin(a) + y) for a in [math.pi / 3 * k for k in range(6)]],
                   "#5fbf74", "plate", 3, .05) for x, y in ((0, 40), (-40, 58), (40, 58), (-20, 84), (22, 84))]
    top = [mouth(26, 42, 14, "#4f7a2e")] + eyes(36, -14) + blush(62, 14) + [ell(150, 126, (0, 0), g, "head")]
    peek = act(top, (0, -48), "head", p=[(0, 0, 0), (24, 0, 0), (31, 0, 26), (43, 0, 26), (51, 0, -4), (58, 0, 0), (FRAMES, 0, 0)])
    limb = [sway([ell(50, 74, (0, 20), g, "leg", shine=False)], (s * x, y), "leg", 11, 45, ph, -s * b)
            for s, x, y, ph, b in ((-1, 82, 46, 0, 58), (1, 82, 46, .5, 58), (-1, 62, 104, .5, 34), (1, 62, 104, 0, 34))]
    return [peek] + plates + [ell(196, 150, (0, 58), s_, "shell"), ell(214, 60, (0, 94), "#e6d79a", "shell edge")] + limb


# ---- bugs --------------------------------------------------------------------- #

def feelers(c, y=-70, dx=20, tip=None):
    return [sway([flat(15, 15, (s * 22, -46), tip or c, "bobble"), line([(0, 0), (s * 5, -28), (s * 22, -46)], c, 6, "stalk")],
                 (s * dx, y), "feeler", 9, 30, .5 if s < 0 else 0) for s in (-1, 1)]


def buzz(c="#d9f1ff", y=8, w=1.0, amp=20, dx=44, op=1):
    out = []
    for s in (-1, 1):
        out.append(sway([line([(s * 14, -6), (s * 82 * w, -44)], lite(c, .5), 4, "vein"),
                         hull([(0, 0), (s * 36, -48 * w), (s * 104 * w, -70 * w), (s * 112 * w, -30), (s * 46, 10)], c, "wing", 4)],
                        (s * dx, y), "wing", amp, 6, 0 if s > 0 else .5))
    return out


def bug_legs(c, ys=(58, 76, 94), x=40):
    return [sway([line([(0, 0), (s * 24, -2), (s * 36, 20)], c, 7, "leg")], (s * x, y), "leg", 7, 22, k * .2)
            for s in (-1, 1) for k, y in enumerate(ys)]


def stinger_bug(c, k, face, angry=False):
    bands = [line([(-w, y), (0, y + 7), (w, y)], k, 15, "band") for w, y in ((42, 62), (40, 88), (26, 112))]
    brow = [line([(s * 14, -54), (s * 56, -66)], k, 9, "brow") for s in (-1, 1)] if angry else []
    abd = sway(bands + [hull([(-52, 34), (0, 26), (52, 34), (54, 80), (28, 122), (0, 136), (-28, 122), (-54, 80)], c, "abdomen"),
                        hull([(-9, 128), (9, 128), (0, 160)], "#6b6473", "stinger", 3, .04)], (0, 20), "abdomen", 5, 22)
    return [mouth(26, 34, 11, "#5a3b2e")] + brow + eyes(38, -20) + blush(64, 12) + [ell(150, 128, (0, -10), face, "head")] + \
        feelers(k) + [abd] + buzz() + bug_legs(k, (44, 60, 78), 36)


@art
def wasp():
    return stinger_bug("#ffd23f", "#3d3644", "#ffd95e")


@art
def hornet():
    return stinger_bug("#ff8f2b", "#4a2f2a", "#ff9f45", True)


@art
def mosquito():
    c = "#8d84a3"
    needle = act([line([(0, 0), (0, 62)], "#ddd6ea", 7, "needle")], (0, 14), "needle",
                 s=[(0, 100, 100), (24, 100, 100), (30, 100, 124), (36, 100, 88), (42, 100, 124), (50, 100, 100), (FRAMES, 100, 100)])
    bands = [line([(-w, y), (0, y + 4), (w, y)], "#ddd6ea", 6, "band") for w, y in ((19, 66), (18, 84), (14, 102))]
    legs = [sway([line([(0, 0), (s * 40, -18), (s * 56, 44)], "#b5accb", 5, "leg", .12)], (s * 22, y), "leg", 6, 22, k * .2)
            for s in (-1, 1) for k, y in enumerate((42, 58, 74))]
    return [needle] + eyes(36, -26, 32, 36) + blush(56, 6, w=20, h=12) + [ell(132, 110, (0, -18), c, "head")] + \
        feelers("#b5accb", -66, 18) + bands + [ell(50, 98, (0, 72), c, "abdomen")] + buzz("#e6ecff", 26, 1.0, 22, 24) + legs


@art
def moth():
    c, b = "#d9b98f", "#8a6a55"
    wing = []
    for s in (-1, 1):
        wing.append(act([flat(19, 21, (s * 68, -34), "#3f3340", "eye core"), flat(38, 40, (s * 68, -34), "#ffe7b8", "eye spot"),
                         flat(24, 24, (s * 52, 48), "#b5794f", "low spot"),
                         line([(s * 40, -74), (s * 88, -66), (s * 112, -30)], "#b5794f", 7, "edge"),
                         hull([(0, -8), (s * 50, -90), (s * 118, -74), (s * 116, -14), (s * 72, 14)], c, "forewing"),
                         hull([(0, 0), (s * 78, 10), (s * 86, 62), (s * 46, 88), (s * 8, 52)], lite(c, .25), "hindwing")],
                        (s * 24, 20), "wing", s=[(0, 100, 100), (11, 74, 103), (22, 100, 100), (34, 74, 103), (45, 100, 100),
                                               (56, 74, 103), (67, 100, 100), (79, 74, 103), (FRAMES, 100, 100)]))
    comb_ = [sway([line([(s * x, -y), (s * (x + 13), -y - 7)], "#fff0d6", 4, "barb") for x, y in ((7, 16), (13, 30), (22, 42))] +
                  [line([(0, 0), (s * 10, -30), (s * 32, -54)], "#fff0d6", 6, "stalk")], (s * 18, -70), "feeler", 8, 30) for s in (-1, 1)]
    fluff = [ell(34, 30, (x, 30), "#fff0d6", "fluff", rim=3, shine=False) for x in (-26, 0, 26)]
    return [mouth(16, 28, 9)] + eyes(32, -26, 30, 34) + blush(52, 2, w=20, h=12) + [ell(118, 104, (0, -24), "#eed7b5", "head")] + \
        comb_ + fluff + [line([(-20, y), (20, y)], "#6b4f40", 6, "band") for y in (62, 80)] + [ell(58, 100, (0, 56), b, "body")] + wing


@art
def ladybug():
    r, k = "#ee3f3f", "#3d3745"
    shells = []
    for s in (-1, 1):
        shells.append(act([flat(w, w, (s * x, y), k, "spot") for x, y, w in ((40, 34, 28), (68, 66, 22), (32, 84, 24))] +
                          [hull([(0, 0), (s * 58, 8), (s * 96, 56), (s * 72, 108), (s * 2, 124)], r, "shell")], (0, 14), "shell",
                          r=[(0, 0), (26, 0), (33, -s * 26), (52, -s * 26), (60, 0), (FRAMES, 0)]))
    under = [sway([hull([(0, 0), (s * 60, 10), (s * 112, 66), (s * 70, 92), (s * 10, 60)], "#e4f3ff", "wing", 3)], (0, 30), "wing",
                  8, 6, .5 if s < 0 else 0) for s in (-1, 1)]
    return [mouth(8, 34, 11, "#f3e9f0")] + eyes(36, -30) + blush(62, -2) + [ell(142, 108, (0, -24), k, "head")] + \
        feelers("#8d849c", -70, 22, r) + shells + under + [ell(150, 124, (0, 72), k, "body")] + bug_legs("#8d849c", (50, 82, 110), 66)


@art
def locust():
    c, d = "#9ccb3f", "#5f8a24"
    big = []
    for s in (-1, 1):
        big.append(act([line([(s * 16, 72), (s * 40, 72)], d, 9, "foot"), tube([(s * 40, -46), (s * 16, 70)], c, 9, "shin"),
                        hull([(-s * 6, 6), (s * 32, -58), (s * 52, -48), (s * 18, 16)], c, "thigh")], (s * 48, 70), "hind leg",
                       r=[(0, 0), (22, 0), (28, s * 13), (34, -s * 7), (44, 0), (58, 0), (64, s * 13), (70, -s * 7), (78, 0), (FRAMES, 0)]))
    wing = [sway([hull([(0, -4), (s * 28, 30), (s * 30, 92), (s * 8, 120), (-s * 4, 60)], lite(c, .35), "wing", 4)], (s * 22, 14), "wing",
                 7, 22, .5 if s < 0 else 0, -s * 8) for s in (-1, 1)]
    ridges = [line([(-22, y), (0, y + 5), (22, y)], d, 5, "ridge") for y in (54, 74, 94)]
    return [mouth(18, 36, 11, "#3f5f1a")] + eyes(40, -30, 34, 40, "#6b3f1e") + blush(60, 6) + \
        [hull([(-68, -40), (0, -80), (68, -40), (50, 24), (0, 44), (-50, 24)], c, "head")] + feelers(d, -70, 18) + \
        ridges + wing + [ell(82, 132, (0, 66), c, "body")] + big + bug_legs(d, (40, 58), 34)


# ---- reptiles and friends --------------------------------------------------------- #

@art
def frog():
    c, l = "#6cc644", "#e6f7b8"
    domes = [ell(74, 70, (s * 48, -64), c, "eye dome", shine=False) for s in (-1, 1)]
    throat = act([ell(104, 46, (0, 0), l, "throat", rim=4)], (0, 46), "throat",
                 s=[(0, 100, 60), (22, 100, 60), (32, 116, 140), (42, 100, 70), (54, 116, 140), (66, 100, 60), (FRAMES, 100, 60)])
    smile = act([line([(-62, -8), (-30, 14), (0, 20), (30, 14), (62, -8)], "#2f6b22", 7, "line")], (0, 16), "smile", s=[
        (0, 100, 100), (30, 100, 100), (40, 106, 116), (58, 106, 116), (70, 100, 100), (FRAMES, 100, 100)])
    spots = [flat(w, w * .7, (x, y), "#4fa52f", "spot") for x, y, w in ((-70, -14, 16), (72, -10, 18), (0, -44, 20))]
    toes = [group([flat(17, 17, (x, 8), "#ffc94a", "toe") for x in (-20, 0, 20)] + [ell(64, 26, (0, 0), c, "foot", shine=False)],
                  transform(pos=(s * 70, 146)), name="foot") for s in (-1, 1)]
    legs = [ell(72, 58, (s * 66, 112), c, "leg", s * 24, shine=False) for s in (-1, 1)]
    return [smile] + [flat(7, 5, (s * 9, -8), "#2f6b22", "nostril") for s in (-1, 1)] + eyes(48, -64, 36, 38) + blush(84, 14) + spots + \
        [ell(212, 136, (0, 0), c, "head")] + domes + [throat] + toes + legs + \
        [ell(88, 74, (0, 98), l, "belly", rim=0), ell(142, 112, (0, 88), c, "body")]


@art
def iguana():
    c, d = "#7cc24a", "#3f8a3a"
    spikes = [sway([hull([(-11, 6), (0, -34 + abs(i - 3) * 3), (11, 6)], "#ff9f4a", "spike", 4, .05)],
                   (22 * (i - 3), -76 + (i - 3) ** 2 * 3.4), "spike", 6, 30, i * .12, (i - 3) * 13) for i in range(7)]
    dew = act([hull([(-32, 0), (32, 0), (14, 46), (0, 56), (-14, 46)], "#ffb35a", "dewlap")], (0, 48), "dewlap",
              s=[(0, 88, 70), (26, 88, 70), (34, 108, 118), (44, 92, 84), (54, 108, 118), (66, 88, 70), (FRAMES, 88, 70)])
    scales = [flat(13, 10, (x, y), d, "scale", 0, 60) for x, y in ((-66, -34), (66, -34), (-76, -14), (76, -14), (-54, 98), (54, 98), (-60, 78), (60, 78))]
    long = sway([line([(28, 4), (22, -16)], d, 8, "ring"), line([(68, -8), (56, -26)], d, 8, "ring"),
                 tube([(0, 0), (46, -4), (84, -34), (78, -76), (54, -70)], c, 24, "tail")], (52, 116), "tail", 10, 45)
    return [mouth(30, 60, 14, "#2f6b2a")] + [flat(7, 6, (s * 10, 14), d, "nostril") for s in (-1, 1)] + eyes(46, -20, iris="#c9641e") + \
        blush(72, 16) + scales + [ell(184, 142, (0, 0), c, "head"), dew] + spikes + feet(c, 48, 142, 52, 26) + \
        [ell(80, 78, (0, 96), "#dff2b0", "belly", rim=0), ell(130, 108, (0, 88), c, "body"), long]


@art
def salamander():
    c, k = "#ff9a2e", "#4a3340"
    spots = [flat(w, w * .72, (x, y), k, "spot", r) for x, y, w, r in ((-50, -48, 30, -20), (8, -62, 24, 0), (58, -44, 28, 20), (-46, 84, 20, 0), (48, 96, 22, 0), (52, 72, 13, 0))]
    gill = [sway([line([(0, 0), (s * 30, -9 + 11 * j)], "#ff5f6b", 9, "gill") for j in (-1, 0, 1)], (s * 88, -10), "gills", 10, 22,
                 .5 if s < 0 else 0) for s in (-1, 1)]
    t = sway([flat(18, 14, (42, 8), k, "tail spot"), flat(15, 12, (82, -24), k, "tail spot"),
              tube([(0, 0), (44, 8), (84, -24), (80, -66)], c, 28, "tail")], (46, 112), "tail", 12, 45)
    legs = [act([flat(10, 10, (x, 48), lite(c, .4), "toe") for x in (-11, 0, 11)] + [ell(30, 56, (0, 20), c, "leg", shine=False)],
                (s * 52, 76), "arm", r=[(0, -s * 40), (26, -s * 40), (32, -s * (100 if s > 0 else 46)), (38, -s * (76 if s > 0 else 36)),
                                         (44, -s * (100 if s > 0 else 46)), (52, -s * 40), (FRAMES, -s * 40)]) for s in (-1, 1)]
    return [grin(20, 58, 17, "#8a3a22")] + eyes(48, -20) + blush(74, 14) + spots[:3] + [ell(190, 140, (0, 0), c, "head")] + gill + legs + \
        spots[3:] + feet(c, 34, 142, 50, 24) + [ell(70, 74, (0, 92), "#ffdf9a", "belly", rim=0), ell(120, 108, (0, 86), c, "body"), t]


@art
def snail():
    s_, k = "#d9824a", "#f7dcae"
    pts = [(math.cos(a) * r, math.sin(a) * r) for a, r in [(i * .62, 62 - i * 3.5) for i in range(17)]]
    shell = sway([line(pts, "#8a4527", 9, "spiral", .18), ell(152, 146, (0, 0), s_, "shell")], (46, 14), "shell", 4, 45)
    stalks = [act(eyes(0, -58, 26, 30)[:1] + [tube([(0, 0), (0, -44)], k, 13, "stalk")], (-82 + s * 26, -14), "eye stalk",
                  r=[(0, s * 9), (24, s * 9), (32, s * 24), (42, s * 2), (54, s * 20), (66, s * 9), (FRAMES, s * 9)]) for s in (-1, 1)]
    face = [group([mouth(0, 34, 11, "#9a6a3a")] + blush(28, -4, w=19, h=11), transform(pos=(-82, 26)), name="face")]
    slide = act([hull([(-60, 0), (-30, -24), (60, -20), (112, -8), (142, 18), (100, 26), (-100, 26), (-112, 6)], k, "foot")], (0, 86), "foot",
                s=[(0, 100, 100), (22, 104, 95), (45, 97, 104), (67, 104, 95), (FRAMES, 100, 100)])
    return face + stalks + [ell(98, 118, (-82, 34), k, "head")] + [shell, slide]


@art
def scorpion():
    c, d = "#d98a3d", "#8a4a24"
    seg = [(0, 0), (66, -22), (108, -78), (106, -146), (62, -190)]
    sting = act([hull([(-10, -12), (-46, 4), (-40, 14), (-4, 12)], "#ffdf7a", "sting", 4), ell(40, 38, (0, 0), d, "bulb", shine=False)],
                (seg[-1][0], seg[-1][1]), "stinger", r=flick(0, -22, 30))
    t = sway([sting] + [ell(42 - i * 3, 40 - i * 3, p, c, "segment") for i, p in reversed(list(enumerate(seg[:-1])))] + [tube(seg, d, 20, "core")], (30, 84), "tail", 6, 45)
    claws = []
    for s in (-1, 1):
        snap = act([hull([(0, 4), (-s * 18, -22), (-s * 6, -48), (s * 6, -20)], d, "pincer", 4)], (-s * 6, -30), "pincer",
                   r=[(0, 0), (24, 0), (29, -s * 28), (34, 0), (39, -s * 28), (45, 0), (FRAMES, 0)])
        claws.append(sway([hull([(-s * 12, -24), (s * 20, -32), (s * 34, -64), (s * 14, -92), (s * 2, -62), (-s * 8, -44)], c, "claw"),
                           snap, tube([(-s * 24, 24), (0, -26)], c, 17, "arm")], (s * 104, 52), "claw", 7, 45, .5 if s < 0 else 0, s * 34))
    legs = [sway([line([(0, 0), (s * 28, -8), (s * 44, 20)], d, 9, "leg")], (s * 60, y), "leg", 8, 22, k * .2)
            for s in (-1, 1) for k, y in enumerate((66, 84, 102))]
    return [mouth(36, 38, 12, "#6b3319")] + eyes(36, -2) + blush(62, 26) + [ell(156, 122, (0, 10), c, "head")] + claws + \
        [line([(-48, 78), (0, 88), (48, 78)], d, 6, "plate"), ell(134, 84, (0, 74), c, "body")] + legs + [t]
