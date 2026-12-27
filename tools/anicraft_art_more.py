"""More redrawn critters: the ones whose app drawing was already detailed."""

import math

from anicraft_art_mammals import CREAM, horn, hoofed, mane, nostrils, outlined_ring
from anicraft_art_others import bubbles, bug_legs, buzz, feelers, fin, fluke, sea_eyes, whale_body
from anicraft_kit import (
    FRAMES, SNIFF, act, art, arms, beak, beast, bird, bird_feet, blush, dark, ell, eyes, feet, flat,
    flick, grin, head, hull, line, lite, mouth, nose, plume, pointy_ears, round_ears, side_ears,
    sway, tail, tube, whiskers, wings,
)
from lottie_kit import group, transform


# ---- cats and dogs ------------------------------------------------------------ #

def cat_tail(c, ring, tip):
    marks = [flat(28, 12, p, ring, "ring", r) for p, r in (((38, -2), -80), ((66, -32), -20))] if ring else []
    return sway([flat(27, 27, (66, -76), tip, "tip")] + marks +
                [tube([(0, 0), (40, -2), (66, -34), (66, -76)], c, 24, "tail")], (48, 124), "tail", 11, 30)


@art
def cat():
    c, d = "#f5a04c", "#cf6f22"
    marks = [line([(x, -76), (x * .8, -46)], d, 9, "stripe") for x in (-20, 0, 20)] + \
            [line([(s * 92, y), (s * 64, y + 4)], d, 8, "stripe") for s in (-1, 1) for y in (-4, 16)]
    return beast(c, CREAM, CREAM, pointy_ears(c, "#f8b9b0", 60, -48, 62, 66, 14), marks=marks, paw=CREAM,
                 face=whiskers(38, 30), eye=dict(dx=42, y=-12, iris="#4d9a4a"), nose_c="#e8707f", nose_w=22,
                 snout=(84, 56, 34), back=[cat_tail(c, d, CREAM)])


@art
def tiger():
    c, k = "#ff9a3d", "#45312b"
    marks = [line([(x, -78), (x * .7, -44)], k, 11, "stripe") for x in (-26, 0, 26)] + \
            [line([(s * 94, y), (s * 62, y + 5)], k, 10, "stripe") for s in (-1, 1) for y in (-10, 12)]
    body = [line([(s * 62, y), (s * 42, y + 4)], k, 9, "body stripe") for s in (-1, 1) for y in (104, 122)]
    return body + beast(c, CREAM, CREAM, round_ears(c, CREAM, 72, -60, 52), marks=marks, paw=CREAM, nose_c="#d9606c",
                        eye=dict(dx=42, y=-14, iris="#3f8f3f"), back=[cat_tail(c, k, k)])


def spotted(c, k, spots, ear, extra=(), **kw):
    marks = [flat(w, w * .8, (x, y), k, "spot") for x, y, w in spots] + list(extra)
    body = [flat(13, 11, (x, y), k, "body spot") for x, y in ((-52, 84), (54, 112), (-54, 108), (50, 86))]
    return body + beast(c, CREAM, CREAM, round_ears(c, ear, 72, -60, 50), marks=marks, paw=CREAM,
                        face=whiskers(40, 32), back=[cat_tail(c, k, k)], **kw)


@art
def cheetah():
    tears = [line([(s * 26, 6), (s * 32, 30), (s * 26, 50)], "#45312b", 8, "tear mark") for s in (-1, 1)]
    return spotted("#ffcf4a", "#45312b", [(0, -62, 12), (-26, -56, 11), (26, -56, 11), (-52, -52, 11), (52, -52, 11),
                                          (-12, -44, 9), (12, -44, 9), (-82, -20, 11), (82, -20, 11), (-84, 4, 9), (84, 4, 9)],
                   "#45312b", tears, cheeks=False, snout=(92, 60, 36))


@art
def leopard():
    c, k, m = "#eea944", "#5b3a26", "#c97f24"
    at = [(0, -60, 25), (-34, -58, 22), (34, -58, 22), (-80, -14, 20), (80, -14, 20)]
    inner = [flat(w * .5, w * .42, (x, y), m, "rosette core") for x, y, w in at]
    return [flat(13, 11, p, k, "body spot") for p in ((-52, 84), (54, 112), (-54, 108), (50, 86))] + \
        beast(c, CREAM, CREAM, round_ears(c, CREAM, 72, -60, 50), paw=CREAM, face=whiskers(40, 32), wave=-1,
              eye=dict(dx=42, y=-12, iris="#c99a1e"), back=[cat_tail(c, k, k)],
              marks=inner + [flat(w, w * .84, (x, y), k, "rosette") for x, y, w in at] +
              [flat(w, w * .8, (x, y), k, "spot") for x, y, w in ((-16, -40, 9), (16, -40, 9), (-86, 10, 10), (86, 10, 10))])


@art
def dog():
    c, d = "#e9ae62", "#a8692f"
    tongue = act([line([(0, 2), (0, 18)], "#d95f75", 3, "crease"), ell(24, 38, (0, 12), "#f98a9c", "tongue", rim=3, shine=False)],
                 (0, 50), "tongue", s=[(0, 100, 100), (11, 100, 122), (22, 100, 100), (34, 100, 122), (45, 100, 100),
                                      (56, 100, 122), (67, 100, 100), (79, 100, 122), (FRAMES, 100, 100)])
    ears = [act([hull([(-s * 12, -10), (s * 26, -4), (s * 38, 46), (s * 20, 90), (-s * 8, 74), (-s * 16, 30)], d, "ear")],
                (s * 82, -46), "ear", r=flick(0, -s * 16, 30 if s < 0 else 50)) for s in (-1, 1)]
    marks = [flat(74, 82, (-44, -16), d, "eye patch", 12)]
    collar = [flat(22, 22, (0, 66), "#ffd04d", "tag"), line([(-54, 46), (0, 60), (54, 46)], "#e5484d", 14, "collar")]
    items = [mouth(38, 46), nose(18, 36), tongue, ell(104, 72, (0, 34), CREAM, "muzzle", rim=0)]
    return [head(ears + items + eyes(42, -16) + marks + blush(76, 20) + [ell(184, 158, (0, 0), c, "head")])] + collar + \
        arms(c, CREAM) + feet(c, pad=CREAM) + [ell(82, 82, (0, 98), CREAM, "belly", rim=0), ell(128, 116, (0, 90), c, "body"),
                                               tail([(0, 0), (34, -14), (54, -52)], c, 20, (52, 116), 26, 11)]


@art
def badger():
    c, k, w = "#75808f", "#39404e", "#fafbfc"
    marks = [hull([(-13, -80), (13, -80), (15, -20), (22, 20), (-22, 20), (-15, -20)], w, "blaze", 0)] + \
            [hull([(s * 24, -74), (s * 58, -58), (s * 72, -10), (s * 48, 26), (s * 22, 24), (s * 16, -20)], k, "mask", 0) for s in (-1, 1)]
    return beast("#a3aebd", "#59637a", w, round_ears(k, w, 74, -54, 42), marks=marks, limb=k, paw="#8d97a6", back=[
        tail([(0, 0), (30, -6), (46, -30)], c, 26, (50, 122))], snout=(76, 56, 36), cheeks=False, body=(132, 118))


@art
def beaver():
    c, l = "#96613d", "#e2b98c"
    t = act([line([(x, -30), (x * 1.2, 26)], "#5b3a26", 4, "hatch") for x in (-16, 0, 16)] +
            [line([(-26, y), (26, y)], "#5b3a26", 4, "hatch") for y in (-16, 4, 22)] + [ell(74, 104, (0, 0), "#7a4a30", "paddle")],
            (88, 108), "tail", r=[(0, 58), (24, 58), (29, 38), (34, 66), (39, 38), (46, 58), (FRAMES, 58)])
    teeth = [flat(15, 24, (s * 8, 56), "#ffffff", "tooth") for s in (-1, 1)]
    log = [flat(20, 20, (-52, 94), "#e8c08a", "log end"), tube([(-52, 94), (52, 94)], "#a8693c", 26, "log")]
    items = [mouth(36, 46), nose(16, 38)] + whiskers(38, 30) + teeth + [ell(106, 66, (0, 36), l, "muzzle", rim=0)] + eyes(44, -16) + \
        blush() + [ell(188, 156, (0, 0), c, "head")] + round_ears(c, l, 76, -58, 40)
    hold = [ell(28, 46, (s * 42, 80), c, "arm", s * 30, shine=False) for s in (-1, 1)]
    return hold + log + [head(items)] + feet("#c9834f", 40, 148, 58, 28) + [ell(94, 84, (0, 100), l, "belly", rim=0),
                                                                        ell(144, 120, (0, 90), c, "body"), t]


@art
def gorilla():
    c, f = "#5b5866", "#a8929a"
    marks = [ell(140, 96, (0, -10), f, "face", rim=0)]
    items = [mouth(56, 60, 13, "#40353c", 6)] + [flat(16, 12, (s * 14, 28), "#4a3c44", "nostril") for s in (-1, 1)] + \
        [line([(s * 14, -48), (s * 62, -56)], "#454250", 13, "brow") for s in (-1, 1)] + eyes(38, -16, iris="#7a4b22") + \
        [ell(132, 78, (0, 44), lite(f, .15), "muzzle", rim=3)] + marks + [ell(186, 164, (0, 0), c, "head")] + \
        [ell(98, 66, (0, -72), c, "crest", shine=False)]
    ears = [ell(34, 40, (s * 96, -6), f, "ear", shine=False) for s in (-1, 1)]
    drum = []
    for s in (-1, 1):
        t0 = 0 if s < 0 else 6
        keys = [(0, -s * 14), (22 + t0, -s * 14)] + [k for b in range(3) for k in
                                                     ((26 + t0 + b * 12, s * 34), (32 + t0 + b * 12, -s * 14))] + [(FRAMES, -s * 14)]
        drum.append(act([ell(56, 48, (0, 74), dark(c, .2), "fist"), ell(48, 92, (0, 32), c, "arm", shine=False)],
                        (s * 78, 44), "arm", r=keys))
    return drum + [head(items + ears, (0, -34))] + feet(c, 42, 148, 60, 32) + \
        [ell(94, 78, (0, 92), "#8d8896", "chest", rim=0), ell(168, 128, (0, 88), c, "body")]


# ---- farm and field -------------------------------------------------------------- #

@art
def cow():
    c, k, p = "#fdf9f2", "#4a434c", "#f7b0bb"
    bell = sway([flat(10, 10, (0, 28), "#8a5a1e", "clapper"), hull([(-13, 0), (13, 0), (19, 24), (-19, 24)], "#ffcf4a", "bell", 4, .08)],
                (0, 58), "bell", 14, 30)
    spots = [flat(48, 42, (-46, 82), k, "body spot"), flat(40, 34, (50, 100), k, "body spot")]
    out = hoofed(c, p, side_ears(c, p, 62, -44, 64, 36, 10), marks=[flat(72, 80, (-44, -30), k, "patch", 14)],
                 line_c="#a8546a", snout_w=128, face_w=150, belly="#ffffff",
                 back=[tail([(0, 0), (36, 14), (52, 48)], c, 9, (60, 80), 12, 30, k)])
    horns = [horn(s, [(0, 0), (8, -22), (4, -40)], "#f1dfb8", 17, (42, -102)) for s in (-1, 1)]
    return out[:1] + [bell, line([(-46, 48), (0, 62), (46, 48)], "#5fa8d9", 11, "collar")] + out[1:6] + spots + out[6:] + horns


@art
def buffalo():
    c, h = "#7b4f40", "#efe0c4"
    horns = [horn(s, [(0, 0), (38, 6), (62, -16), (58, -52)], h, 20, (56, -92)) for s in (-1, 1)]
    fringe = mane(dark(c, .25), [(-30, -106, 46), (30, -106, 46), (0, -112, 56), (-14, -90, 38), (14, -90, 38)], 6)
    ring = sway([outlined_ring(0, 12, 26, "#ffd04d")], (0, 26), "nose ring", 14, 30)
    hump = [ell(168, 118, (0, 60), dark(c, .2), "shoulders")]
    out = hoofed(c, "#a87860", side_ears(c, "#d9a68f", 64, -40, 56, 32, 14), snout_w=128, face_w=150, back=hump)
    return fringe + [head([ring], (0, -34), 4)] + out + horns


@art
def camel():
    c = "#e2b878"
    humps = [ell(84, 124, (s * 66, 44), dark(c, .1), "hump", s * 14) for s in (-1, 1)]
    tuft = plume(0, -98, "#a8773f", 4, 20, 38, 20)
    rug = [flat(11, 11, (x, 76), "#ffd04d", "bead") for x in (-44, -22, 0, 22, 44)] + \
          [hull([(-66, 58), (0, 68), (66, 58), (70, 104), (0, 114), (-70, 104)], "#3f9fb5", "blanket", 4)]
    lashes = [line([(s * 60, -36), (s * 72, -44)], "#5b4030", 5, "lash") for s in (-1, 1)]
    return tuft + rug + [head(lashes, (0, -34), 4)] + hoofed(c, "#f3dcb2", side_ears(c, "#e9b7a4", 58, -48, 46, 28, -14), back=humps, snout_w=120)


@art
def deer():
    c, a = "#c98a55", "#e9cfa4"
    ant = [sway([tube([(s * 14, -28), (s * 40, -44)], a, 9, "branch"), tube([(s * 20, -50), (s * 6, -76)], a, 9, "branch"),
                 tube([(0, 0), (s * 16, -34), (s * 34, -80)], a, 11, "antler")], (s * 30, -100), "antler", 3, 45, .2) for s in (-1, 1)]
    dots = [flat(11, 9, (x, y), "#fff3dc", "fawn spot") for x, y in ((-52, 70), (-60, 90), (52, 70), (60, 90), (-46, 106), (48, 106))]
    out = hoofed(c, CREAM, side_ears(c, "#f3bfae", 58, -44, 66, 36, -8), snout_w=98,
                 marks=[flat(9, 8, (x, y), "#fff3dc", "freckle") for x, y in ((-10, -58), (10, -58), (0, -44))])
    leaf = sway([hull([(0, 0), (14, -18), (34, -14), (24, 4)], "#7cc04b", "leaf", 3)], (28, 30), "leaf", 12, 30)
    nose_ = head([nose(22, 36, 22, "#4a342c")], (0, -34), 4)
    return [nose_, leaf] + ant + out[:6] + dots + out[6:]


@art
def elephant():
    c, l = "#93a5bd", "#f3bccb"
    ears = [act([hull([(0, -44), (s * 58, -58), (s * 84, -8), (s * 58, 48), (s * 12, 40)], l, "inner", 0),
                 hull([(-s * 8, -58), (s * 70, -78), (s * 108, -8), (s * 74, 66), (s * 4, 54)], c, "outer")], (s * 66, -14), "ear",
                r=[(0, 0), (22, s * 11), (45, 0), (67, s * 11), (FRAMES, 0)]) for s in (-1, 1)]
    trunk = act([line([(-15, y), (15, y)], dark(c, .25), 4, "wrinkle") for y in (18, 34, 50)] +
                [tube([(0, 0), (0, 50), (14, 82), (42, 84)], c, 38, "trunk", 5)], (0, 8), "trunk",
                r=[(0, 0), (22, 0), (32, -34), (40, -24), (48, -34), (60, 0), (FRAMES, 0)])
    tusks = [hull([(s * 24, 40), (s * 40, 38), (s * 44, 66), (s * 32, 74)], "#fffaf0", "tusk", 3) for s in (-1, 1)]
    items = [trunk] + tusks + eyes(44, -22) + blush(66, 16) + [ell(170, 152, (0, 0), c, "head")] + ears
    toes = [flat(12, 9, (s * 42 + x, 152), "#eef2f7", "toe") for s in (-1, 1) for x in (-15, 0, 15)]
    return toes + feet(c, 42, 142, 60, 38) + [head(items, (0, -34))] + [ell(98, 80, (0, 96), lite(c, .3), "belly", rim=0),
                                                                    ell(158, 122, (0, 88), c, "body")]


@art
def pig():
    c, d = "#fbb0c2", "#ee7f9c"
    snout = act([flat(15, 21, (s * 17, 0), "#b04a68", "nostril") for s in (-1, 1)] + [ell(86, 60, (0, 0), d, "snout")], (0, 26), "snout", s=SNIFF)
    ears = [act([hull([(-s * 24, 6), (s * 4, -44), (s * 40, -26), (s * 24, 12)], c, "ear")], (s * 58, -58), "ear",
                r=flick(s * 6, s * 18, 30 if s < 0 else 50)) for s in (-1, 1)]
    curl = sway([line([(0, 0), (18, -4), (22, -22), (8, -26), (8, -10), (30, -10)], d, 9, "curl")], (66, 100), "tail", 16, 15)
    items = [snout, mouth(60, 38, 11, "#a8405f")] + eyes(44, -20) + blush(76, 20, "#ff6f8f") + ears + [ell(198, 160, (0, 0), c, "head")]
    mud = [flat(24, 16, (42, 118), "#a8784f", "mud", 14), flat(14, 10, (56, 98), "#a8784f", "mud")]
    return [head(items)] + mud + arms(c, d) + feet(d, 38, 146, 48, 28) + [ell(92, 78, (0, 98), "#ffd3dd", "belly", rim=0),
                                                                     ell(142, 118, (0, 90), c, "body"), curl]


@art
def sheep():
    w, f = "#fdfaf4", "#5b5060"
    puffs = [ell(66, 62, (r * math.cos(a) * 1.05, 46 + 62 * math.sin(a)), w, "wool", rim=4, shine=False)
             for r in (82,) for a in [2 * math.pi * k / 11 for k in range(11)]]
    top = [ell(56, 50, (x, y), w, "wool", rim=4, shine=False) for x, y in ((0, -76), (-34, -64), (34, -64))]
    ears = side_ears(f, "#f3b6c0", 58, -20, 52, 28, 20)
    items = top + [mouth(38, 32, 10, "#f3e6ea", 4), nose(24, 22, 14, "#f3a6b4")] + eyes(34, -3) + blush(50, 20, w=20, h=12) + \
        [ell(128, 128, (0, 0), f, "head")] + ears
    fleece = act([ell(168, 126, (0, 46), w, "fleece", rim=0)] + puffs, (0, 34), "fleece",
                 s=[(0, 100, 100), (22, 103, 97), (45, 98, 103), (67, 103, 97), (FRAMES, 100, 100)])
    return [head(items, (0, -26), 5)] + [fleece] + [ell(26, 50, (s * 34, 148), f, "leg", shine=False) for s in (-1, 1)]


# ---- birds -------------------------------------------------------------------- #

@art
def owl():
    c, l = "#a8703f", "#f7e0b8"
    discs = [ell(82, 86, (s * 36, -28), l, "face disc", rim=4, shine=False) for s in (-1, 1)]
    tufts = [hull([(s * 26, -78), (s * 74, -112), (s * 78, -54)], c, "ear tuft", 5, .08) for s in (-1, 1)]
    vees = [line([(x - 9, y), (x, y + 8), (x + 9, y)], c, 5, "feather", corners=(1,)) for x, y in ((-22, 44), (0, 44), (22, 44), (-11, 62), (11, 62), (0, 80))]
    body = [beak(-6, 28, 28)] + eyes(36, -28, 42, 46, "#d98a1e")
    turn = act(body + discs + [ell(178, 132, (0, -28), c, "head")] + tufts, (0, 0), "head",
               r=[(0, 0), (24, 0), (32, 13), (42, 13), (52, -13), (62, -13), (70, 0), (FRAMES, 0)])
    return [turn] + vees + wings(dark(c, .16), "#7a4a28", 70, 26, 46, 92) + [ell(110, 104, (0, 50), l, "belly", rim=0),
                                                                        ell(166, 160, (0, 32), c, "body")] + bird_feet("#f0a23a", 28, 124)


@art
def eagle():
    c, w = "#7d5138", "#ffffff"
    hook = act([hull([(-28, -14), (0, -24), (28, -14), (22, 14), (4, 40), (-10, 16)], "#ffc234", "hook")], (0, 8), "beak", r=flick(0, 8, 28))
    brows = [line([(s * 14, -46), (s * 58, -60)], "#d9d3cc", 11, "brow") for s in (-1, 1)]
    ruff = [ell(38, 40, (x, 40 - abs(x) * .16), w, "ruff", rim=4, shine=False) for x in (-60, -30, 0, 30, 60)]
    big = []
    for s in (-1, 1):
        big.append(act([hull([(s * 60, 34), (s * 88, 28), (s * 92, 74), (s * 72, 60), (s * 62, 92), (s * 46, 66)], "#4f3326", "tips", 0, .1),
                        hull([(0, -16), (s * 60, -28), (s * 104, 14), (s * 98, 78), (s * 76, 62), (s * 64, 98), (s * 44, 72), (s * 24, 90), (0, 44)],
                             dark(c, .12), "wing", 5, .12)], (s * 60, 40), "wing",
                       r=[(0, 0), (22, 0), (29, -s * 34), (37, s * 8), (45, -s * 34), (55, 0), (FRAMES, 0)]))
    return [hook] + brows + eyes(36, -24, iris="#d98a1e") + [ell(148, 134, (0, -18), w, "head")] + ruff + big + \
        [ell(84, 70, (0, 92), "#a8734f", "belly", rim=0), ell(150, 132, (0, 72), c, "body")] + bird_feet("#ffc234", 28, 144)


@art
def pigeon():
    c = "#94a3b8"
    collar = [line([(-56, 24), (0, 42), (56, 24)], "#4fbf95", 14, "green collar"), line([(-60, 38), (0, 56), (60, 38)], "#a77bd6", 12, "purple collar")]
    bars = [line([(s * 84, y), (s * 100, y + 6)], "#4a5568", 8, "wing bar") for s in (-1, 1) for y in (64, 80)]
    top = act([beak(4, 32, 26, "#5b6272"), flat(26, 13, (0, -6), "#ffffff", "cere")] + eyes(34, -28, iris="#ef6a2f") + blush(54, 0, w=20, h=12) +
              [ell(140, 124, (0, -22), c, "head")], (0, 0), "head",
              p=[(0, 0, 0), (22, 0, 0), (27, 0, 13), (32, 0, -5), (37, 0, 13), (42, 0, 0), (62, 0, 0), (67, 0, 13), (73, 0, 0), (FRAMES, 0, 0)])
    t = sway([hull([(-18, 0), (18, 0), (26, 64), (-26, 64)], "#64738a", "tail")], (-42, 92), "tail", 8, 30, 0, 44)
    return [top] + collar + wings("#7f8fa6", None, 70, 32, 44, 84) + [ell(98, 78, (0, 78), "#c5cfdd", "belly", rim=0),
                                                                 ell(160, 144, (0, 56), c, "body")] + bird_feet("#ef7f8f", 28, 134) + [t]


@art
def cockatoo():
    c, y = "#fbfcfe", "#ffd43a"
    crest = act([hull([(-10, 6), (-15, -52), (x * .3, -84), (15, -52), (10, 6)], y, "feather", 4) for x in (0,)] +
                [group([hull([(-9, 6), (-14, -46), (0, -76), (14, -46), (9, 6)], y, "feather", 4)], transform(rotation=r), "feather")
                 for r in (-26, 26, -50, 50)], (0, -80), "crest", s=[(0, 100, 74), (24, 100, 74), (32, 108, 116), (54, 104, 108), (66, 100, 74), (FRAMES, 100, 74)])
    bill = act([hull([(-24, -14), (0, -26), (24, -14), (20, 12), (2, 32), (-12, 12)], "#6b7488", "bill")], (0, 10), "beak", r=flick(0, 10, 28))
    return bird(c, None, "#e3e9f2", "#ffe27a", bill, dict(dx=38, y=-28), crest=[crest], legs="#8d97a6", size=(168, 190))


# ---- sea ------------------------------------------------------------------------ #

@art
def dolphin():
    c = "#57b8ea"
    snout = [mouth(26, 34, 10, "#1f5f94"), ell(74, 36, (0, 12), lite(c, .22), "snout", 8)]
    dors = sway([hull([(-24, 10), (-22, -36), (-40, -70), (10, -40), (28, 10)], dark(c, .12), "dorsal")], (-14, -70), "dorsal", 5, 30)
    ball = act([hull([(-26, -4), (0, -9), (26, -2), (0, 6)], "#ffffff", "band", 0), ell(52, 52, (0, 0), "#ff7a59", "ball")], (118, -78), "ball",
               r=[(0, 0), (45, 180), (FRAMES, 360)], p=[(0, 0, 0), (22, 0, 0), (34, 0, -26), (46, 0, 0), (FRAMES, 0, 0)])
    return [ball] + sea_eyes(50, -18) + [group(snout, transform(pos=(104, 14), rotation=-6), name="snout")] + \
        [fin(dark(c, .12))] + whale_body(c, "#eefaff") + [dors, fluke(c, amp=16)] + bubbles(-70, -66)


@art
def goldfish():
    c, d = "#ff9f2e", "#ff7a1f"
    scales = [line([(x - 11, y), (x, y + 11), (x + 11, y)], "#e8671a", 5, "scale", .3) for x, y in ((-46, -18), (-22, -18), (-58, 6), (-34, 6), (-10, 6), (-46, 30), (-22, 30))]
    t = sway([hull([(12, -10), (-34, -66), (-86, -72), (-62, -26), (-84, 2), (-58, 28), (-78, 70), (-30, 58), (12, 12)], "#ffc04d", "tail fin"),
              ], (-78, 0), "tail", 15, 22)
    top = sway([hull([(-50, 14), (-34, -32), (6, -46), (40, -20), (46, 14)], "#ffc04d", "dorsal")], (-4, -66), "dorsal", 6, 22)
    pect = sway([hull([(0, -10), (-42, 4), (-48, 32), (-12, 26)], "#ffc04d", "fin", 4)], (18, 34), "fin", 18, 15)
    return sea_eyes(48, -12, 28) + [group([mouth(0, 26, 10, "#a8401a")], transform(pos=(58, 24)), name="smile"),
                                    flat(22, 13, (88, 14), "#ff6f5e", "cheek", 0, 60), pect] + scales + \
        [hull([(-86, 0), (-50, -52), (16, -72), (82, -50), (108, 0), (80, 52), (14, 70), (-50, 48)], c, "body"), t, top] + bubbles(112, -36)


def pincer_arm(c, d, s, x, y, base, size=1.0, amp=8):
    z = size
    thumb = act([hull([(0, 4), (-s * 24 * z, -20 * z), (-s * 14 * z, -52 * z), (s * 4 * z, -24 * z)], d, "thumb")], (-s * 8 * z, -36 * z), "thumb",
                r=[(0, 0), (22, 0), (27, -s * 30), (32, 0), (37, -s * 30), (43, 0), (62, 0), (67, -s * 30), (73, 0), (FRAMES, 0)])
    return sway([hull([(-s * 16 * z, -24 * z), (s * 26 * z, -34 * z), (s * 48 * z, -72 * z), (s * 22 * z, -106 * z), (s * 8 * z, -60 * z), (-s * 12 * z, -44 * z)],
                      c, "claw"), thumb, tube([(0, 16), (0, -30 * z)], c, 20, "arm")], (s * x, y), "claw", amp, 45, .5 if s < 0 else 0, s * base)


@art
def crab():
    c, d = "#f4574a", "#c9362f"
    stalks = [act(eyes(0, -40, 28, 32)[:1] + [tube([(0, 0), (0, -30)], c, 13, "stalk")], (s * 34, -36), "eye stalk", r=flick(s * 8, s * 14, 26)) for s in (-1, 1)]
    legs = [sway([line([(0, 0), (s * 34, 8), (s * 46, 38)], d, 11, "leg")], (s * 70, y), "leg", 10, 22, k * .25) for s in (-1, 1) for k, y in enumerate((18, 36, 52))]
    spots = [flat(w, w * .7, (x, y), "#ff8f7a", "spot") for x, y, w in ((-62, -16, 18), (62, -16, 18), (0, -32, 22))]
    return stalks + [grin(20, 54, 19, "#7a1f1c")] + blush(62, 14, "#ffb0a0") + spots + \
        [hull([(-104, 0), (-70, -44), (0, -56), (70, -44), (104, 0), (74, 48), (0, 62), (-74, 48)], c, "shell")] + \
        [pincer_arm(c, d, s, 108, 4, 14) for s in (-1, 1)] + legs


@art
def crayfish():
    c, d = "#e0652f", "#a8401f"
    feel = [sway([line([(0, 0), (s * 34, -34), (s * 90, -46)], d, 5, "feeler")], (s * 18, -62), "feeler", 11, 30, .5 if s < 0 else 0) for s in (-1, 1)]
    seg = [ell(w, 32, (0, y), c if i % 2 else lite(c, .14), "segment") for i, (w, y) in enumerate(((100, 60), (88, 82), (74, 104)))]
    fan = sway([ell(30, 54, (0, 24), d, "fan", r, shine=False) for r in (0, -34, 34, -64, 64)], (0, 116), "tail", 9, 22)
    legs = [sway([line([(0, 0), (s * 30, 6), (s * 42, 26)], d, 8, "leg")], (s * 44, y), "leg", 9, 22, k * .2) for s in (-1, 1) for k, y in enumerate((44, 64, 84))]
    return [mouth(20, 38, 12, "#6b2413")] + eyes(34, -20) + blush(56, 10, "#ffb58f") + [hull([(-60, -20), (-34, -64), (0, -84), (34, -64), (60, -20), (54, 40), (0, 60), (-54, 40)], c, "head")] + \
        [pincer_arm(c, d, s, 78, 14, 24, .92) for s in (-1, 1)] + seg + [fan] + legs + feel


# ---- bugs ------------------------------------------------------------------------- #

@art
def bee():
    c, k = "#ffd233", "#4a3a34"
    bands = [line([(-w, y), (0, y + 9), (w, y)], k, 17, "band") for w, y in ((66, 44), (54, 76))]
    pot = act([line([(-16, -20), (16, -20)], "#b5702a", 9, "lid"), hull([(-18, -14), (18, -14), (23, 10), (14, 24), (-14, 24), (-23, 10)], "#f0932f", "honey pot", 4)],
              (0, 116), "honey pot", r=flick(0, 14, 34))
    return [mouth(14, 34, 11)] + eyes(38, -22) + blush(64, 4) + feelers(k, -62, 24) + [pot] + bands + \
        [ell(172, 172, (0, 14), c, "body"), hull([(-9, 92), (9, 92), (0, 122)], "#6b6473", "stinger", 3, .04)] + buzz("#dff3ff", -26, 1.05, 24, 48) + bug_legs(k, (66, 88), 58)


@art
def ant():
    c, d = "#d9483b", "#8f2a24"
    crumb = act([flat(8, 6, (-8, -4), "#c98a4a", "crumb"), flat(6, 6, (9, 6), "#c98a4a", "crumb"), hull([(-28, 10), (-22, -14), (4, -22), (28, -8), (24, 16), (0, 20)], "#f3cf94", "bread", 4)],
                (0, -128), "bread", p=[(0, 0, 0), (22, 0, 0), (30, 0, -12), (38, 0, 0), (46, 0, -12), (54, 0, 0), (FRAMES, 0, 0)])
    lift = [act([line([(0, 0), (s * 22, -40), (-s * 24, -96)], d, 9, "arm")], (s * 50, -28), "arm", r=flick(0, s * 5, 26)) for s in (-1, 1)]
    return [crumb, mouth(-10, 34, 11, "#5b1a17")] + eyes(36, -42) + blush(58, -18, "#ff9f8f") + lift + feelers(d, -86, 32, c) + [ell(142, 118, (0, -40), c, "head")] + \
        [ell(70, 58, (0, 38), c, "thorax"), line([(-34, 90), (0, 98), (34, 90)], d, 6, "ring"), ell(108, 92, (0, 94), c, "abdomen")] + bug_legs(d, (36, 58, 84), 32)


@art
def firefly():
    k, r = "#4b5872", "#ef6a5a"
    glow = act([ell(78, 58, (0, 0), "#fff27a", "lamp", rim=4), flat(122, 104, (0, 0), "#ffe95a", "glow", 0, 45), flat(168, 146, (0, 0), "#ffe95a", "halo", 0, 20)], (0, 116), "glow",
               s=[(0, 82, 82), (22, 114, 114), (45, 82, 82), (67, 114, 114), (FRAMES, 82, 82)])
    rings = [line([(-w, y), (0, y + 6), (w, y)], "#2f3a52", 5, "ring") for w, y in ((42, 50), (44, 72))]
    return [mouth(-6, 34, 11, "#e9eef7")] + eyes(36, -38) + blush(60, -14) + feelers("#8d9bb8", -84, 24, "#ffe95a") + [ell(140, 116, (0, -36), k, "head")] + \
        [ell(98, 38, (0, 24), r, "collar", shine=False), glow] + rings + [ell(106, 116, (0, 66), k, "body")] + buzz("#e6f1ff", 18, .95, 20, 38) + bug_legs("#8d9bb8", (46, 66, 86), 46)


@art
def caterpillar():
    c, d = "#93cf4a", "#5b9428"
    segs = []
    for i in range(4):
        x, w = 118 - i * 44, 66 + i * 4
        segs.append(sway([flat(17, 17, (6, -14), "#ffd84d" if i % 2 else "#ff8fae", "dot"), ell(w, w, (0, 0), c if i % 2 else lite(c, .16), "segment"),
                          ell(22, 18, (0, w / 2.0), "#ff9f4a", "foot", rim=3, shine=False)], (x, 38), "segment", 0.1, 30))
    # the hump travels down the body, one segment after another
    crawl = [act([g], (0, 0), "segment", p=[(0, 0, 0), (10 + (3 - i) * 8, 0, 0), (20 + (3 - i) * 8, 0, -22), (30 + (3 - i) * 8, 0, 0),
                                            (FRAMES, 0, 0)]) for i, g in enumerate(segs)]
    top = [mouth(28, 38, 12, "#3f6b1a")] + eyes(32, -10) + blush(52, 16) + feelers(d, -56, 22, "#ff8fae") + [ell(130, 124, (0, 0), c, "head")]
    return [head(top, (-66, 4), 6)] + crawl[::-1]


# ---- dragons and other scales --------------------------------------------------------- #

def back_spikes(c, n=5, y=-82, h=36, spread=24):
    m = (n - 1) / 2.0
    return [sway([hull([(-13, 8), (0, -h + abs(i - m) * 5), (13, 8)], c, "spike", 4, .05)], ((i - m) * spread, y + (i - m) ** 2 * 4), "spike", 5, 30, i * .12, (i - m) * 13)
            for i in range(n)]


@art
def dragon():
    c, b = "#4fbf6b", "#ffe59a"
    bat = [act([line([(0, 0), (s * 60, -34)], dark("#ff8a4a", .2), 5, "bone"),
                hull([(0, 16), (s * 26, -50), (s * 92, -76), (s * 84, -30), (s * 98, 6), (s * 62, 2), (s * 52, 32), (s * 26, 18)], "#ff8a4a", "wing", 5, .1)], (s * 52, 56), "wing",
               r=[(0, 0), (22, 0), (29, -s * 24), (36, s * 6), (43, -s * 24), (52, 0), (FRAMES, 0)]) for s in (-1, 1)]
    horns = [horn(s, [(0, 0), (8, -24), (24, -42)], "#fff0cc", 16, (44, -66)) for s in (-1, 1)]
    fire = act([hull([(-7, 0), (-13, 22), (0, 44), (13, 22), (7, 0)], "#ffe95a", "core", 0), hull([(-13, -4), (-26, 26), (-8, 50), (0, 70), (10, 48), (26, 26), (13, -4)], "#ff7a2f", "flame", 4)],
               (0, 42), "fire", s=[(0, 0, 0), (28, 0, 0), (36, 110, 110), (42, 90, 100), (48, 112, 116), (54, 92, 96), (62, 0, 0), (FRAMES, 0, 0)])
    lines_ = [line([(-28, y), (0, y + 5), (28, y)], "#e8bf5a", 5, "belly line") for y in (80, 98, 116)]
    items = [fire, mouth(42, 52, 14, "#2a6b3a")] + nostrils(20, 16, "#2f7a45", 11, 9) + [ell(112, 66, (0, 34), lite(c, .25), "muzzle", rim=0)] + eyes(44, -18, iris="#e8642a") + blush(76, 14) + \
        [ell(184, 154, (0, 0), c, "head")]
    t = sway([hull([(88, -58), (72, -92), (104, -88), (118, -58)], "#ff8a4a", "tail tip", 4, .06), tube([(0, 0), (46, 8), (84, -20), (94, -62)], c, 28, "tail")], (46, 118), "tail", 9, 30)
    return [head(items + horns + back_spikes("#ff8a4a", 3, -84))] + lines_ + arms(c, None, wave=0) + feet(c) + [ell(82, 86, (0, 98), b, "belly", rim=0), ell(130, 118, (0, 90), c, "body")] + bat + [t]


@art
def dinosaur():
    c, o = "#5cc2a0", "#ff9f5a"
    items = [grin(34, 62, 22, "#2a5f52")] + nostrils(14, 14, "#2f7a68", 10, 8) + eyes(46, -20) + blush(76, 14) + \
        [flat(w, w * .8, (x, y), "#3f9f82", "spot") for x, y, w in ((-62, -44, 15), (62, -44, 15), (-78, -24, 11), (78, -24, 11))] + [ell(188, 150, (0, 0), c, "head")]
    tiny = [act([ell(22, 38, (0, 14), c, "arm", shine=False)], (s * 50, 66), "arm", r=[(0, -s * 50), (24, -s * 50), (29, -s * 92), (34, -s * 40), (39, -s * 92), (44, -s * 40), (52, -s * 50), (FRAMES, -s * 50)])
            for s in (-1, 1)]
    t = sway([tube([(0, 0), (48, 10), (92, -6), (116, -36)], c, 34, "tail", 5)] + [hull([(x - 11, y), (x + 3, y - 32), (x + 15, y - 2)], o, "spike", 4, .05) for x, y in ((36, -6), (66, -10))], (46, 116), "tail", 9, 30)
    lines_ = [line([(-28, y), (0, y + 5), (28, y)], "#d9c98a", 5, "belly line") for y in (84, 102, 120)]
    return tiny + [head(items + back_spikes(o, 5, -78), (0, -32), 5)] + lines_ + feet(c, 42, 146, 62, 32, "#d9f5e6") + [ell(88, 90, (0, 98), "#fff0c0", "belly", rim=0), ell(142, 122, (0, 90), c, "body"), t]


@art
def crocodile():
    c, d = "#6fae4a", "#3f7a2f"
    jaw = [(0, 0, 0), (24, 0, 0), (31, 0, 22), (37, 0, 2), (43, 0, 22), (50, 0, 0), (FRAMES, 0, 0)]
    teeth = [hull([(x - 9, 0), (x + 9, 0), (x, 16)], "#ffffff", "tooth", 0, .03) for x in (-50, -25, 0, 25, 50)]
    upper = [flat(12, 9, (s * 18, 14), d, "nostril") for s in (-1, 1)] + [ell(162, 64, (0, 32), lite(c, .14), "snout")]
    lower = act([hull([(-62, 0), (62, 0), (52, 30), (0, 40), (-52, 30)], "#8f3a45", "mouth", 0), hull([(-68, -4), (68, -4), (60, 34), (0, 48), (-60, 34)], c, "jaw")], (0, 48), "jaw", p=jaw)
    domes = [ell(62, 58, (s * 42, -52), c, "eye dome", shine=False) for s in (-1, 1)]
    items = eyes(42, -52, 34, 36, "#c98a1e") + upper + [group(teeth, transform(pos=(0, 56)), name="teeth"), lower] + blush(76, 4) + domes + [ell(174, 128, (0, -8), c, "head")]
    bumps = [flat(18, 11, (x, y), d, "scale") for x, y in ((-50, 88), (50, 88), (-56, 110), (56, 110))]
    t = sway([hull([(x - 10, y), (x, y - 26), (x + 12, y - 4)], d, "ridge", 3, .05) for x, y in ((40, -4), (68, -8), (94, -22))] + [tube([(0, 0), (48, 8), (92, -6), (120, -34)], c, 28, "tail", 5)], (46, 120), "tail", 11, 30)
    return [head(items, (0, -26))] + bumps + arms(c, None, 58, 66, 30, 52, 1) + feet(c, 40, 148, 58, 28) + [ell(82, 72, (0, 106), "#e3efb0", "belly", rim=0), ell(140, 110, (0, 94), c, "body"), t]
