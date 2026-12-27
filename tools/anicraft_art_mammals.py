"""Redrawn mammals for the AniCraft documents. See anicraft_kit for the parts."""

from anicraft_kit import (
    FRAMES, act, art, arms, beast, blush, dark, ell, eyes, feet, flat, flick, grin, head,
    hull, line, lite, long_ears, mouth, nose, plume, pointy_ears, round_ears,
    side_ears, sway, tail, tube, whiskers,
)

CREAM, INK = "#fdf3e3", "#3a2a2a"


def nostrils(y, dx=20, c="#7a5548", w=15, h=11):
    return [flat(w, h, (s * dx, y), c, "nostril") for s in (-1, 1)]


def hoofed(c, muzzle, ears, extra=(), marks=(), hoof="#4a3a34", back=(), eye=None,
           face_w=138, snout_w=116, belly=None, line_c="#6a4a40"):
    """A long-faced grazer: narrow head, broad soft muzzle, hooves."""
    face = [mouth(66, 40, 9, line_c, 5)] + nostrils(46, 22, line_c)
    items = (face + [ell(snout_w, 78, (0, 50), muzzle, "muzzle", rim=4)]
             + eyes(**(eye or dict(dx=40, y=-20)))
             + blush(62, 14, w=24, h=14) + list(marks)
             + [ell(face_w, 164, (0, 0), c, "head")])
    return (list(extra) + [head(items + list(ears), (0, -34), 4)]
            + [ell(46, 22, (s * 34, 152), hoof, "hoof", shine=False) for s in (-1, 1)]
            + [ell(38, 62, (s * 34, 126), c, "leg", shine=False) for s in (-1, 1)]
            + [ell(84, 70, (0, 104), belly or lite(c, 0.35), "belly", rim=0, shine=False),
               ell(142, 112, (0, 92), c, "body", shine=False)] + list(back))


def horn(s, pts, c, w=16, pos=(0, 0), name="horn"):
    return sway([tube([(s * x, y) for x, y in pts], c, w, "horn")],
                (s * pos[0], pos[1]), name, 2.5, 45, 0.2)


def mane(c, pts=((0, 0, 40),), amp=6):
    return [sway([ell(r, r * 1.15, (0, 0), c, "lock", shine=False)], (x, y), "mane", amp, 30,
                 i * 0.13) for i, (x, y, r) in enumerate(pts)]


@art
def bear():
    c, m = "#9a6b45", "#e3bf95"
    return beast(c, m, m, round_ears(c, m), paw=m, nose_w=36)


@art
def polar_bear():
    c = "#f4f8fc"
    scarf = [hull([(-62, 44), (0, 60), (62, 44), (64, 62), (0, 80), (-64, 62)], "#e5484d",
                  "scarf", 4),
             sway([hull([(-12, 0), (12, 0), (15, 46), (-9, 48)], "#c93a40", "scarf end", 4, 0.1)],
                  (34, 66), "scarf end", 9, 30)]
    return beast(c, "#ffffff", "#ffffff", round_ears(c, "#c9d8e6", 66), nose_w=36,
                 front=scarf, paw="#c9d8e6", wave=-1)


@art
def panda():
    ink, w = "#37343f", "#fbfbf7"
    patches = [flat(62, 74, (s * 44, -8), ink, "eye patch", s * 24) for s in (-1, 1)]
    bamboo = act([hull([(6, -40), (34, -58), (44, -40), (24, -30)], "#7cc04b", "leaf", 3),
                  tube([(0, -46), (0, 44)], "#8fcf5a", 13, "stalk", 3),
                  ], (-70, 70), "bamboo", r=flick(-14, 16, 30))
    return beast(w, "#ffffff", "#ffffff", round_ears(ink, "#5a5666"), limb=ink,
                 paw="#6b6678", marks=patches, front=[bamboo], nose_w=28, snout=(84, 60, 36))


@art
def red_panda():
    c = "#d9592b"
    marks = [flat(50, 30, (s * 46, -46), CREAM, "brow", s * 14) for s in (-1, 1)] + \
            [flat(54, 60, (s * 70, 26), CREAM, "cheek fur", s * 20) for s in (-1, 1)] + \
            [line([(s * 48, 8), (s * 56, 46)], "#9c3a1c", 11, "tear mark") for s in (-1, 1)]
    ring = [sway([flat(30, 13, (44, -20), CREAM, "ring", -40),
                  flat(30, 13, (62, -58), CREAM, "ring", -15),
                  tube([(0, 0), (40, -14), (62, -52), (58, -92)], c, 36, "tail")],
                 (50, 122), "tail", 10, 30)]
    return beast(c, "#5b2d24", CREAM, pointy_ears(c, CREAM, 64, -46, 60, 56, 20),
                 limb="#5b2d24", marks=marks, back=ring, snout=(80, 56, 34), cheeks=False)


@art
def raccoon():
    c = "#8d93a1"
    marks = [flat(84, 48, (s * 46, -8), "#3b3e4a", "mask", s * 16) for s in (-1, 1)] + \
            [flat(62, 26, (s * 44, -44), "#eef0f4", "brow", s * 12) for s in (-1, 1)]
    ring = [sway([flat(34, 14, (40, -14), "#3b3e4a", "ring", -45),
                  flat(34, 14, (60, -46), "#3b3e4a", "ring", -20),
                  flat(34, 16, (62, -84), "#3b3e4a", "ring"),
                  tube([(0, 0), (38, -12), (60, -46), (62, -86)], c, 34, "tail")],
                 (50, 122), "tail", 10, 30)]
    return beast(c, "#d7dbe3", "#eef0f4", pointy_ears(c, "#d7dbe3", 64, -46, 56, 54, 20),
                 marks=marks, back=ring, limb="#5d6270", snout=(86, 58, 34), cheeks=False)


@art
def koala():
    c = "#a5b1bd"
    ears = [act([ell(54, 54, (0, 2), "#f3d3dc", "inner", rim=0, shine=False),
                 ell(88, 84, (0, 0), c, "outer", shine=False)], (s * 92, -40), "ear",
                r=flick(0, s * 12, 30 if s < 0 else 50)) for s in (-1, 1)]
    big = act([flat(16, 12, (-8, -20), "#ffffff", "shine", 0, 55),
               ell(42, 60, (0, 0), "#40434f", "nose", rim=0, shine=False)], (0, 16), "nose",
              s=[(0, 100, 100), (28, 100, 100), (34, 112, 92), (42, 100, 100), (FRAMES, 100, 100)])
    leaf = act([line([(0, 30), (0, -26)], "#6d9a3c", 6, "stem"),
                hull([(0, 0), (-26, -22), (-6, -44)], "#8cc152", "leaf", 3),
                hull([(0, -8), (26, -26), (8, -52)], "#7ab045", "leaf", 3)],
               (70, 74), "eucalyptus", r=flick(12, 14, 34))
    base = beast(c, "#eef2f5", None, ears, face=[big], nose_w=4, front=[leaf], wave=-1,
                 eye=dict(dx=48, y=-16), snout=(100, 60, 46), nose_c="#40434f")
    return base


@art
def sloth():
    c, f = "#a98a6d", "#ead9bf"
    marks = [flat(66, 34, (s * 48, -4), "#5c4332", "eye patch", s * 24) for s in (-1, 1)] + \
            [ell(150, 118, (0, 6), f, "face", rim=0)]
    branch = [tube([(-150, 128), (0, 122), (150, 130)], "#7a5233", 22, "branch"),
              flat(34, 18, (124, 108), "#7cc04b", "leaf", -30)]
    slow = [act([ell(36, 104, (0, 40), c, "arm", shine=False)]
                + [line([(x, 88), (x + 2, 106)], "#f4ead8", 6, "claw") for x in (-9, 0, 9)],
                (s * 72, 26), "arm", r=[(0, s * 6), (45, -s * 8), (FRAMES, s * 6)])
            for s in (-1, 1)]
    items = [mouth(40, 66, 15, "#5c4332", 5), nose(20, 32, 20, INK)] + eyes(44, -8, 28, 28) + marks \
        + [ell(188, 160, (0, 0), c, "head")]
    return slow + [head(items, (0, -30), 5, 90)] + branch + [ell(134, 116, (0, 84), c, "body")]


@art
def meerkat():
    c = "#d8b07c"
    marks = [flat(54, 48, (s * 40, -14), "#6b4b36", "eye patch", s * 18) for s in (-1, 1)]
    items = [mouth(34, 34, 10), nose(18, 24)] + [ell(66, 50, (0, 32), CREAM, "muzzle", rim=0)] \
        + eyes(38, -14, 28, 32) + marks + [ell(150, 134, (0, 0), c, "head")]
    ears = [ell(32, 32, (s * 72, -16), "#6b4b36", "ear", shine=False) for s in (-1, 1)]
    look = act(items + ears, (0, -56), "head", p=[(0, 0, 0), (22, 0, 0), (28, -9, -6), (40, -9, -6),
                                                 (46, 9, -8), (60, 9, -8), (66, 0, 0), (FRAMES, 0, 0)],
               r=[(0, 0), (22, 0), (28, -7), (40, -7), (46, 7), (60, 7), (66, 0), (FRAMES, 0)])
    return [look] + arms(c, "#8a6242", 38, 46, 24, 58, 0) + feet(c, 28, 146, 44, 24) + \
        [ell(56, 110, (0, 82), CREAM, "belly", rim=0), ell(96, 156, (0, 72), c, "body")] + \
        [tail([(0, 0), (34, 10), (58, -16)], c, 14, (34, 130), tip="#6b4b36")]


@art
def otter():
    c = "#8a5f45"
    shell = act([line([(x, 14), (x * 1.6, -10)], "#d98f7a", 3, "groove") for x in (-9, 0, 9)] +
                [hull([(-24, 10), (-20, -14), (0, -24), (20, -14), (24, 10), (0, 18)], "#ffc9a8",
                      "shell", 4)], (0, 96), "shell",
                p=[(0, 0, 0), (24, 0, 0), (30, 0, -16), (36, 0, 0), (42, 0, -16), (48, 0, 0),
                   (FRAMES, 0, 0)])
    holds = [act([ell(28, 56, (0, 22), c, "arm", shine=False)], (s * 50, 66), "arm",
                 r=[(0, s * 46), (24, s * 46), (30, s * 62), (36, s * 46), (42, s * 62),
                    (48, s * 46), (FRAMES, s * 46)]) for s in (-1, 1)]
    items = [mouth(38, 44), nose(20, 34)] + whiskers(38, 30) + \
        [ell(98, 66, (0, 34), "#ecd3b4", "muzzle", rim=0)] + eyes(44, -14) + blush(72, 22) + \
        [ell(182, 146, (0, 0), c, "head")]
    ears = [ell(34, 32, (s * 78, -50), c, "ear", shine=False) for s in (-1, 1)]
    return holds + [shell, head(items + ears)] + feet(dark(c, .15), 40) + \
        [ell(86, 86, (0, 98), "#ecd3b4", "belly", rim=0), ell(130, 122, (0, 88), c, "body"),
         tail([(0, 0), (44, 14), (84, -4)], c, 26, (40, 128))]


@art
def skunk():
    ink, w = "#4b4658", "#ffffff"
    marks = [hull([(-14, -82), (14, -82), (9, -34), (0, -14), (-9, -34)], w, "blaze", 0)]
    plume_tail = [sway([hull([(-4, 0), (18, -60), (6, -128), (44, -160), (70, -120), (58, -50),
                              (22, 6)], w, "stripe", 0),
                        hull([(-22, 6), (-18, -70), (-14, -150), (48, -190), (104, -136),
                              (92, -44), (36, 16)], ink, "tail")], (56, 116), "tail", 8, 45)]
    return beast(ink, w, None, round_ears(ink, "#7d768e", 68, -56, 42), marks=marks,
                 back=plume_tail, smile_c="#d9d3e6", nose_c="#ff9fb0", nose_w=24,
                 paw="#7d768e", wave=-1)


@art
def squirrel():
    c = "#c9743a"
    acorn = act([hull([(-19, -8), (19, -8), (14, -22), (0, -28), (-14, -22)], "#7a4e2c", "cap", 3),
                 hull([(-15, -8), (15, -8), (11, 12), (0, 22), (-11, 12)], "#d9a15a", "nut", 3)],
                (0, 92), "acorn", r=[(0, 0), (26, 0), (31, 14), (36, -12), (41, 12), (47, 0), (FRAMES, 0)])
    hold = [act([ell(26, 52, (0, 20), c, "arm", shine=False)], (s * 48, 68), "arm",
                r=[(0, s * 52), (26, s * 52), (31, s * 62), (36, s * 48), (41, s * 62),
                   (47, s * 52), (FRAMES, s * 52)]) for s in (-1, 1)]
    bushy = sway([hull([(18, 0), (40, -46), (30, -100), (58, -134), (86, -100), (74, -30),
                        (42, 6)], lite(c, .35), "tail light", 0),
                  hull([(0, 14), (18, -50), (8, -120), (56, -170), (112, -122), (100, -20),
                        (48, 24)], c, "tail")], (46, 118), "tail", 7, 30)
    items = [mouth(36, 40), nose(20, 24)] + [ell(88, 62, (0, 34), CREAM, "muzzle", rim=0)] + \
        eyes(42, -14) + blush() + [ell(172, 146, (0, 0), c, "head")]
    return hold + [acorn, head(items + pointy_ears(c, CREAM, 50, -52, 44, 58, 10))] + \
        feet(c) + [ell(80, 82, (0, 98), CREAM, "belly", rim=0), ell(122, 114, (0, 90), c, "body"),
                   bushy]


@art
def hamster():
    c = "#f0b266"
    seed = act([line([(0, -10), (0, 10)], "#ffffff", 3, "stripe"),
                hull([(0, -20), (13, 6), (0, 18), (-13, 6)], "#5b5563", "seed", 3)],
               (0, 88), "seed", p=[(0, 0, 0), (26, 0, 0), (32, 0, -22), (44, 0, -22), (50, 0, 0), (FRAMES, 0, 0)])
    pouch = [act([ell(62, 56, (0, 0), CREAM, "pouch", rim=0)], (s * 62, 32), "pouch",
                 s=[(0, 100, 100), (34, 100, 100), (40, 118, 112), (46, 104, 100), (52, 118, 112),
                    (60, 100, 100), (FRAMES, 100, 100)]) for s in (-1, 1)]
    items = [mouth(32, 34, 10), nose(18, 20, 13, "#e8808a")] + eyes(46, -14) + \
        blush(76, 18) + pouch + [ell(204, 160, (0, 0), c, "head")]
    hold = [ell(26, 44, (s * 26, 84), c, "arm", s * 40, shine=False) for s in (-1, 1)]
    return [seed] + hold + [head(items + round_ears(c, "#f8c4c4", 72, -62, 46))] + \
        feet("#f8c4c4", 34, 144, 44, 22) + [ell(104, 84, (0, 94), CREAM, "belly", rim=0),
                                            ell(156, 114, (0, 90), c, "body")]


@art
def guinea_pig():
    c, b = "#f7ead6", "#b06a3b"
    marks = [hull([(-20, -84), (20, -84), (12, -30), (18, 4), (-18, 4), (-12, -30)], c, "blaze", 0),
             flat(94, 104, (-56, -22), b, "patch", 14), flat(90, 100, (58, -22), "#5b4238", "patch", -14)]
    fluff = plume(0, -72, c, 3, 24, 40, 34, 7)
    return fluff + beast(c, "#ffffff", "#ffffff", side_ears(b, "#f3b6b6", 82, -34, 50, 40, 20),
                         marks=marks, size=(206, 164), nose_c="#e8808a", nose_w=22,
                         limb=c, paw="#f3b6b6", body=(160, 112), snout=(88, 60, 36), wave=0)


@art
def mouse():
    c, p = "#aeb4c2", "#f7b9c6"
    cheese = act([flat(13, 11, (-8, 2), "#e09a1f", "hole"), flat(9, 8, (14, 8), "#e09a1f", "hole"),
                  hull([(-32, 16), (-28, -8), (30, -18), (34, 16)], "#ffd04d", "cheese", 4, 0.05,
                       (0, 1, 2, 3))], (0, 92), "cheese", r=flick(0, 9, 30))
    ears = [act([ell(56, 56, (0, 2), p, "inner", rim=0, shine=False),
                 ell(86, 86, (0, 0), c, "outer", shine=False)], (s * 78, -66), "ear",
                r=flick(0, s * 12, 30 if s < 0 else 50)) for s in (-1, 1)]
    curl = tail([(0, 0), (40, 14), (70, -10), (62, -44), (86, -62)], p, 9, (44, 126))
    items = [mouth(34, 34), nose(20, 22, 15, "#ef7f95")] + whiskers(30, 26) + eyes(38, -12) + \
        blush(64, 20) + [ell(164, 138, (0, 0), c, "head")]
    hold = [ell(24, 46, (s * 34, 82), c, "arm", s * 38, shine=False) for s in (-1, 1)]
    return [cheese] + hold + [head(items + ears)] + feet(p, 30, 144, 44, 22) + \
        [ell(76, 78, (0, 96), "#eceff5", "belly", rim=0), ell(116, 106, (0, 92), c, "body"), curl]


@art
def mole():
    c, p = "#6d5a68", "#f7a7b4"
    specs = [line([(-14, -8), (0, -12), (14, -8)], "#ffd04d", 6, "bridge")] + \
            [outlined_ring(s * 38, -10, 60, "#ffd04d") for s in (-1, 1)]
    snout = act([flat(12, 8, (-6, -8), "#ffffff", "shine", 0, 70),
                 ell(38, 28, (0, 0), p, "snout", rim=4)], (0, 26), "snout",
                r=flick(0, 16, 30))
    items = [snout, mouth(48, 34, 9, "#f0dfe8", 4)] + specs + eyes(38, -10, 22, 24) + \
        [ell(172, 146, (0, 0), c, "head")]
    paddles = [act([line([(x, 40), (x * 1.25, 58)], "#fff1e0", 7, "claw") for x in (-15, 0, 15)] +
                   [ell(54, 46, (0, 26), p, "paw", shine=False)], (s * 62, 78), "paw",
                   r=[(0, -s * 30), (24, -s * 30), (30, -s * 74), (36, -s * 24), (42, -s * 74),
                      (50, -s * 30), (FRAMES, -s * 30)]) for s in (-1, 1)]
    dirt = [ell(56, 38, (x, 142), "#8a5a3a", "dirt") for x in (-88, 88)] + \
           [ell(236, 56, (0, 150), "#a06b45", "molehill")]
    return paddles + dirt + [head(items)] + [ell(142, 128, (0, 88), c, "body")]


def outlined_ring(x, y, d, c):
    from lottie_kit import ellipse, outlined, transform
    return outlined(ellipse(d, d), c, 6, transform(pos=(x, y)), "lens")


@art
def hedgehog():
    c, f = "#8a6248", "#f6dcbc"
    import math
    spikes = []
    for ring, (r, n, h, col) in enumerate([(84, 15, 40, c), (100, 17, 40, dark(c, .2))]):
        for i in range(n):
            a = math.radians(180 + 40 - 20 + (i - (n - 1) / 2.0) * 250 / n + 70)
            x, y = r * math.cos(a), r * math.sin(a)
            spikes.append(sway([hull([(-13, 8), (0, -h), (13, 8)], col, "spike", 3, 0.05, (0, 1, 2))],
                               (x, y - 12), "spike", 5, 30, i * 0.09, math.degrees(a) + 90))
    items = [mouth(44, 38), nose(28, 28)] + eyes(40, -2) + blush(66, 28) + \
        [ell(154, 124, (0, 16), f, "face")]
    return [head(items, (0, -6), 3)] + arms(f, None, 50, 62, 26, 50, 1) + feet(f, 32, 136, 44, 24) + \
        [ell(118, 100, (0, 84), f, "belly", rim=0)] + spikes + [ell(208, 206, (0, 8), dark(c, .1), "coat")]


@art
def porcupine():
    c = "#6b5a55"
    import math
    quills = []
    for r, n in ((70, 11), (88, 13)):
        for i in range(n):
            a = math.radians(-90 + (i - (n - 1) / 2.0) * 200 / n)
            quills.append(sway([line([(0, -56), (0, -80)], "#fff6e6", 8, "quill tip"),
                                line([(0, 0), (0, -76)], "#b99b80", 9, "quill")],
                               (r * math.cos(a), r * math.sin(a) + 4), "quill", 5, 30, i * 0.1,
                               math.degrees(a) + 90))
    return beast(c, "#cbb6a6", "#d9c5b4", round_ears(c, "#cbb6a6", 74, -44, 38), back=quills,
                 paw="#cbb6a6", wave=1, nose_w=36)


@art
def rabbit():
    c, p = "#f6efe8", "#f9b6c4"
    carrot = act([line([(0, -26), (-10, -48)], "#6fb545", 8, "leaf"),
                  line([(0, -26), (10, -50)], "#7cc04b", 8, "leaf"),
                  line([(-10, -6), (2, -4)], "#d9691b", 3, "crease"),
                  hull([(-17, -22), (17, -22), (12, 14), (0, 42), (-12, 14)], "#ff8a2b", "carrot", 4)],
                 (0, 92), "carrot", r=flick(24, 12, 30))
    teeth = [flat(12, 18, (s * 6, 50), "#ffffff", "tooth") for s in (-1, 1)]
    items = [mouth(36, 44)] + teeth + [nose(20, 24, 15, "#ef7f95")] + whiskers(34, 28, "#d9cbbd") + \
        eyes(42, -12) + blush(70, 24) + [ell(174, 148, (0, 0), c, "head")]
    hold = [ell(26, 48, (s * 34, 88), c, "arm", s * 42, shine=False) for s in (-1, 1)]
    return [carrot] + hold + [head(items + long_ears(c, p), (0, -14))] + feet(c, 38, 148, 58, 28, p) + \
        [ell(78, 78, (0, 104), "#ffffff", "belly", rim=0), ell(122, 110, (0, 98), c, "body"),
         flat(44, 42, (62, 122), "#ffffff", "bobtail")]


@art
def fox():
    c = "#ee7d2e"
    marks = [hull([(s * 6, 26), (s * 48, 14), (s * 104, 10), (s * 78, 58), (s * 30, 74), (s * 4, 70)],
                  CREAM, "ruff", 0) for s in (-1, 1)]
    brush = [sway([hull([(66, -96), (84, -124), (102, -92), (92, -66)], CREAM, "tip", 0),
                   hull([(0, 12), (28, -30), (50, -90), (86, -130), (110, -84), (94, -14), (46, 24)],
                        c, "tail")], (44, 118), "tail", 11, 30)]
    return beast(c, CREAM, None, pointy_ears(c, "#5a3328", 62, -46, 68, 86, 12, "#4a2a24"),
                 marks=marks, limb="#4a2a24", back=brush, snout=(80, 56, 38), nose_w=28,
                 eye=dict(dx=44, y=-14, iris="#7a4a18"), cheeks=False)


@art
def wolf():
    c = "#7f8da0"
    marks = [hull([(s * 4, 20), (s * 44, 10), (s * 104, 0), (s * 82, 52), (s * 34, 74), (s * 4, 70)],
                  "#e9eef4", "ruff", 0) for s in (-1, 1)] + \
            [flat(34, 16, (s * 42, -48), "#e9eef4", "brow", s * 14) for s in (-1, 1)]
    brush = [sway([hull([(0, 12), (26, -30), (46, -84), (84, -110), (104, -66), (88, -8), (44, 22)],
                        c, "tail")], (44, 118), "tail", 9, 30)]
    howl = act([ell(30, 34, (0, 0), "#5a2f38", "howl", rim=0, shine=False)], (0, 56), "howl",
               s=[(0, 40, 14), (30, 40, 14), (38, 100, 110), (56, 94, 100), (66, 40, 14), (FRAMES, 40, 14)])
    return beast(c, "#e9eef4", None, pointy_ears(c, "#4f5a6b", 60, -48, 66, 88, 8), marks=marks,
                 face=[howl], back=brush, smile=False, nose_w=32, cheeks=False, wave=0,
                 eye=dict(dx=44, y=-14, iris="#f2b632"))


@art
def hyena():
    c = "#c9a06a"
    spots = [flat(w, h, (x, y), "#6b4a34", "spot") for x, y, w, h in
             [(-74, -26, 20, 16), (74, -26, 20, 16), (-84, 4, 14, 12), (84, 4, 14, 12), (-60, -54, 14, 12),
              (60, -54, 14, 12)]]
    body_spots = [flat(16, 13, (x, y), "#6b4a34", "body spot") for x, y in
                  [(-52, 82), (52, 82), (-56, 108), (56, 108)]]
    laugh = [grin(46, 62, 24, "#5a2f28")]
    return plume(0, -72, "#6b4a34", 5, 16, 40, 18, 7) + body_spots + \
        beast(c, lite(c, .4), "#6f5544", round_ears(c, "#6b4a34", 74, -58, 56), marks=spots,
              face=laugh, smile=False, limb=c, paw="#6f5544", snout=(104, 78, 36))


@art
def lion():
    c, m = "#f2b655", "#b5601f"
    import math
    fringe = [sway([ell(62, 78, (0, -20), m if i % 2 else dark(m, .12), "lock", shine=False)],
                    (92 * math.cos(a), 84 * math.sin(a) - 30), "mane", 6, 30, i * .11,
                    math.degrees(a) + 90)
              for i, a in enumerate(math.radians(k * 360 / 14.0) for k in range(14))]
    roar = beast(c, CREAM, CREAM, round_ears(c, "#c97b3a", 66, -56, 46), size=(176, 156),
                 paw=CREAM, nose_c="#8a4a34", nose_w=34)
    return roar + [ell(210, 200, (0, -30), m, "mane base", shine=False)] + fringe[::-1] + \
        [tail([(0, 0), (44, 6), (74, -28), (96, -30)], c, 12, (46, 124), tip=m)]


@art
def monkey():
    c, f = "#8f5a3a", "#f3cfa4"
    ears = [act([ell(34, 38, (0, 2), f, "inner", rim=0, shine=False),
                 ell(58, 62, (0, 0), c, "outer", shine=False)], (s * 98, -8), "ear",
                r=flick(0, s * 12, 30 if s < 0 else 50)) for s in (-1, 1)]
    marks = [flat(86, 88, (s * 34, -14), f, "eye fur") for s in (-1, 1)]
    items = [mouth(46, 66, 16, "#6b3f2a")] + [flat(9, 7, (s * 8, 26), "#6b3f2a", "nostril") for s in (-1, 1)] + \
        eyes(36, -14) + [ell(134, 80, (0, 38), f, "muzzle", rim=0)] + marks + blush(68, 32) + \
        [ell(184, 162, (0, 0), c, "head")]
    banana = act([hull([(-10, -34), (4, -36), (24, -4), (14, 30), (0, 36), (4, 4)], "#ffd84d", "banana", 4)],
                 (-82, 74), "banana", r=flick(-10, 20, 30))
    return [banana] + plume(0, -106, c, 3, 14, 28, 30) + [head(items + ears)] + arms(c, f) + \
        feet(f, 34) + [ell(76, 80, (0, 98), f, "belly", rim=0), ell(122, 112, (0, 90), c, "body"),
                       tail([(0, 0), (52, 4), (78, -36), (56, -62), (40, -42)], c, 13, (44, 126))]


@art
def lemur():
    c, w, ink = "#a9adb8", "#f7f7fa", "#3a3a46"
    marks = [flat(64, 66, (s * 42, -12), ink, "eye patch", s * 20) for s in (-1, 1)] + \
            [ell(158, 122, (0, 8), w, "face", rim=0)]
    pts = [(0, 0), (46, -12), (72, -58), (62, -112), (84, -160)]
    rings = [flat(34, 15, p, ink, "ring", r) for p, r in
             [((26, -4), -80), ((60, -30), -45), ((70, -68), 5), ((62, -104), 0), ((72, -142), 25)]]
    return beast(c, w, w, round_ears(w, ink, 72, -62, 50), marks=marks, limb=c, paw=ink,
                 eye=dict(dx=42, y=-12, iris="#f59b1e"), snout=(70, 54, 36), cheeks=False,
                 back=[sway(rings + [tube(pts, w, 28, "tail")], (46, 122), "tail", 9, 45)], wave=-1)


@art
def kangaroo():
    c, l = "#c98a56", "#f3d9b6"
    joey = act([flat(9, 6, (0, 10), INK, "nose")] +
               [flat(9, 11, (s * 11, -2), INK, "eye") for s in (-1, 1)] +
               [ell(50, 42, (0, 0), "#dba36f", "head", rim=4)] +
               [ell(15, 32, (s * 14, -30), "#dba36f", "ear", s * 12, rim=3, shine=False) for s in (-1, 1)],
               (0, 92), "joey", p=[(0, 0, 14), (24, 0, 14), (32, 0, -6), (56, 0, -6), (64, 0, 14), (FRAMES, 0, 14)])
    pocket = [hull([(-44, 100), (0, 112), (44, 100), (36, 138), (0, 150), (-36, 138)], l, "pouch", 4)]
    items = [mouth(48, 34), nose(32, 28)] + [ell(76, 62, (0, 42), l, "muzzle", rim=0)] + eyes(40, -12) + \
        blush(62, 22) + [ell(152, 150, (0, 0), c, "head")]
    return pocket + [joey, head(items + long_ears(c, "#f6b9a6", 40, -58, 34, 88, 16), (0, -38))] + \
        arms(c, None, 52, 52, 24, 48, 1) + feet(c, 48, 150, 70, 26) + \
        [ell(88, 100, (0, 90), l, "belly", rim=0), ell(136, 134, (0, 86), c, "body"),
         tail([(0, 0), (46, 14), (92, 4)], c, 26, (42, 132), 7)]


@art
def walrus():
    c, l = "#a8705a", "#d9a68f"
    tusks = [hull([(s * 14, 50), (s * 34, 50), (s * 30, 92), (s * 22, 112)], "#fffaf0", "tusk", 4)
             for s in (-1, 1)]
    pads = [flat(5, 5, (s * x, y), "#7a4a3a", "whisker dot") for s in (-1, 1) for x, y in
            [(22, 28), (38, 34), (26, 42)]] + \
        [ell(66, 54, (s * 30, 34), l, "whisker pad", rim=4) for s in (-1, 1)]
    items = [nose(8, 34)] + pads + tusks + whiskers(56, 34, "#fff3e6", 34) + eyes(42, -26) + \
        [ell(184, 158, (0, 0), c, "head")]
    fl = [act([ell(42, 92, (0, 36), c, "flipper", shine=False)], (s * 88, 58), "flipper",
              r=[(0, -s * 40), (26, -s * 40), (32, -s * 74), (38, -s * 36), (44, -s * 74), (52, -s * 40),
                 (FRAMES, -s * 40)]) for s in (-1, 1)]
    return [head(items)] + fl + [ell(118, 84, (0, 104), l, "belly", rim=0),
                                 ell(214, 136, (0, 86), c, "body")] + \
        [ell(62, 28, (s * 34, 154), c, "tail fin", s * 14, shine=False) for s in (-1, 1)]


@art
def seal():
    c, l = "#8fa3b5", "#dfe8ef"
    ball = act([hull([(-30, -4), (-10, -9), (12, -8), (30, 2), (10, 6), (-12, 5)], "#ffffff", "band", 0),
                flat(18, 14, (-9, -17), "#ffffff", "shine", -20, 60), ell(62, 62, (0, 0), "#ef4f5f", "ball")],
               (0, -132), "ball", r=[(0, 0), (45, 180), (FRAMES, 360)],
               p=[(0, 0, 0), (22, 0, 0), (33, 0, -18), (45, 0, 0), (52, 0, -7), (59, 0, 0), (FRAMES, 0, 0)])
    items = [mouth(38, 46), nose(20, 34)] + whiskers(42, 32) + [ell(92, 60, (0, 34), l, "muzzle", rim=0)] + \
        eyes(42, -14) + blush(70, 20) + [ell(178, 146, (0, 0), c, "head")]
    fl = [sway([ell(40, 88, (0, 34), c, "flipper", shine=False)], (s * 66, 66), "flipper", 14, 30,
               0.5 if s < 0 else 0, -s * 48) for s in (-1, 1)]
    return [ball, head(items)] + fl + [ell(92, 88, (0, 96), l, "belly", rim=0), ell(148, 134, (0, 82), c, "body")] + \
        [ell(58, 26, (s * 30, 150), c, "tail fin", s * 18, shine=False) for s in (-1, 1)]


@art
def platypus():
    c, b = "#8a6248", "#f0a63c"
    bill = act([flat(8, 6, (s * 14, -8), "#8a5512", "nostril") for s in (-1, 1)] +
               [flat(70, 14, (0, -12), "#ffffff", "shine", 0, 25),
                hull([(-52, -10), (0, -24), (52, -10), (62, 10), (0, 26), (-62, 10)], b, "bill")],
               (0, 34), "bill", s=GRIN_WIDE)
    items = [bill] + eyes(42, -18) + blush(74, 12) + [ell(180, 146, (0, 0), c, "head")]
    flap = act([line([(-14, -10), (10, 34)], "#5b3c2a", 4, "hatch"), line([(14, -12), (-12, 30)], "#5b3c2a", 4, "hatch"),
                ell(54, 86, (0, 6), "#6f4a34", "paddle")], (84, 112), "tail",
               r=[(0, 64), (24, 64), (30, 40), (36, 72), (42, 40), (48, 64), (FRAMES, 64)])
    return [head(items)] + arms(c, b, wave=-1) + feet(b, 40, 146, 62, 26) + \
        [ell(84, 78, (0, 96), "#d9b48f", "belly", rim=0), ell(136, 112, (0, 88), c, "body"), flap]


GRIN_WIDE = [(0, 100, 100), (28, 100, 100), (34, 108, 118), (40, 98, 96), (46, 108, 118),
             (54, 100, 100), (FRAMES, 100, 100)]


@art
def donkey():
    c = "#8f8a94"
    return plume(0, -98, "#4b4550", 3, 18, 40, 22) + \
        hoofed(c, "#efe6dc", long_ears(c, "#e9c3bd", 44, -58, 38, 100, 18),
               marks=[flat(58, 54, (s * 40, -20), "#d9d3d6", "eye ring") for s in (-1, 1)],
               back=[tail([(0, 0), (34, 16), (50, 44)], c, 10, (60, 80), tip="#4b4550")])


@art
def horse():
    c, m = "#b9713c", "#5b3423"
    locks = mane(m, [(-10, -96, 48), (22, -84, 44), (58, -58, 44), (72, -22, 44), (74, 16, 42), (72, 50, 38)])
    out = hoofed(c, "#e9c7a4", pointy_ears(c, "#e9b7a4", 46, -66, 34, 46, 10),
                 marks=[hull([(-11, -66), (11, -66), (8, -10), (0, 14), (-8, -10)], CREAM, "blaze", 0)],
                 back=[tail([(0, 0), (40, 14), (54, 58)], m, 26, (58, 76), 14)])
    return [head(locks[:1], (0, -34), 4)] + out + [head(locks[1:], (0, -34), 4)]


@art
def zebra():
    c, k = "#fafafa", "#34323c"
    bars = [line([(s * 68, y), (s * 40, y + 10)], k, 10, "stripe") for s in (-1, 1) for y in (-4, 16)] + \
           [line([(s * 8, -80), (s * 12, -50)], k, 9, "stripe") for s in (-1, 1)] + \
           [line([(s * 34, -72), (s * 30, -50)], k, 9, "stripe") for s in (-1, 1)]
    body = [line([(s * 68, y), (s * 38, y + 6)], k, 10, "body stripe") for s in (-1, 1) for y in (74, 94, 114)]
    crest = mane(k, [(0, -100, 40)] )
    out = hoofed(c, "#55525f", pointy_ears(c, "#c9c3cf", 48, -62, 38, 50, 14), marks=bars, line_c="#e9e6ef",
                 belly="#ffffff", hoof=k, back=[tail([(0, 0), (34, 16), (48, 46)], c, 10, (60, 80), tip=k)])
    return [head(crest, (0, -34), 4)] + out[:-4] + body + out[-4:]


@art
def okapi():
    c = "#7a3f2e"
    st = [line([(s * 20, y), (s * 52, y)], "#fbf3ea", 8, "leg stripe") for s in (-1, 1) for y in (108, 124)]
    horns = [sway([tube([(0, 0), (s * 4, -34)], "#c9966b", 14, "horn")], (s * 24, -110), "horn", 3, 45)
             for s in (-1, 1)]
    out = hoofed(c, "#4a2a24", side_ears(c, "#e9b7a4", 60, -50, 78, 42, -18),
                 marks=[flat(70, 60, (s * 34, 6), "#e9d9cc", "cheek fur") for s in (-1, 1)], line_c="#f0dcd0")
    return st + out + horns


@art
def giraffe():
    c, s_ = "#f7c65a", "#b5702c"
    spots = [flat(w, h, (x, y), s_, "spot", r) for x, y, w, h, r in
             [(-50, -52, 26, 20, 20), (50, -52, 26, 20, -20), (0, -64, 22, 16, 0)]]
    neck_spots = [flat(24, 20, p, s_, "neck spot", 15) for p in
                  [(-12, 40), (14, 64), (-14, 90), (-40, 118), (42, 116), (12, 124)]]
    oss = [sway([flat(22, 22, (s * 4, -40), "#7a4522", "knob"), tube([(0, 0), (s * 4, -36)], c, 13, "horn")],
                (s * 24, -70), "horn", 4, 45, 0.2) for s in (-1, 1)]
    chew = act([line([(-34, 0), (30, 2)], "#6fa53c", 6, "twig"), flat(28, 14, (42, -6), "#7cc04b", "leaf", -30),
                flat(24, 13, (28, 12), "#8fcf5a", "leaf", 30)], (30, 52), "leaves", r=flick(0, 14, 26))
    items = [chew, mouth(50, 40, 9, "#8a5a3a")] + nostrils(32, 18, "#a5703f", 12, 9) + \
        [ell(98, 66, (0, 38), "#fdebc2", "muzzle", rim=4)] + eyes(38, -16) + blush(60, 14, w=22) + spots + \
        [ell(134, 138, (0, 0), c, "head")]
    return [head(items + side_ears(c, "#f3b6a0", 58, -34, 60, 32, -8) + oss, (0, -62), 6)] + \
        [ell(44, 22, (s * 32, 156), "#7a4522", "hoof", shine=False) for s in (-1, 1)] + \
        [ell(34, 50, (s * 32, 134), c, "leg", shine=False) for s in (-1, 1)] + neck_spots + \
        [tube([(0, -10), (0, 100)], c, 62, "neck", 5), ell(138, 88, (0, 110), c, "body")]


@art
def goat():
    c = "#f4ede3"
    beard = sway([hull([(-18, 0), (18, 0), (8, 34), (0, 48), (-8, 34)], "#d9cbb8", "beard", 4)],
                 (0, 50), "beard", 9, 30)
    horns = [horn(s, [(0, 0), (14, -34), (40, -48), (58, -30)], "#c9a97c", 15, (26, -104)) for s in (-1, 1)]
    out = hoofed(c, "#ffffff", side_ears(c, "#f6bdbd", 60, -40, 70, 32, 22),
                 marks=[flat(66, 76, (-44, -28), "#c9905c", "patch", 12)],
                 eye=dict(dx=40, y=-20, iris="#d9a02b"))
    return out[:1] + [beard] + out[1:] + horns


@art
def llama():
    c = "#f3e3cc"
    fluff = mane(lite(c, .3), [(-26, -108, 44), (24, -110, 46), (0, -122, 48)], 5)
    blanket = [flat(12, 12, (x, 84), "#ffd04d", "bead") for x in (-40, -14, 14, 40)] + \
              [hull([(-60, 64), (0, 74), (60, 64), (68, 112), (0, 124), (-68, 112)], "#e5487a", "blanket", 4)]
    ears = [act([ell(12, 40, (0, -20), "#f3b6a6", "inner", rim=0, shine=False),
                 ell(28, 66, (0, -22), c, "outer", shine=False)], (s * 48, -98), "ear",
                r=flick(s * 12, s * 14, 30 if s < 0 else 50)) for s in (-1, 1)]
    return fluff + blanket + ears + hoofed(c, "#fffaf0", [], marks=[], snout_w=92, face_w=132,
                                           line_c="#7a5a4a")


@art
def moose():
    c, a = "#7d5640", "#e0bd8c"
    ant = [sway([hull([(0, 0), (s * 26, -14), (s * 34, -52), (s * 52, -26), (s * 70, -62), (s * 82, -26),
                       (s * 108, -46), (s * 100, 0), (s * 56, 18)], a, "antler", 5, 0.1)],
                (s * 44, -84), "antler", 3, 45, 0.2) for s in (-1, 1)]
    bell = sway([ell(26, 48, (0, 18), dark(c, .15), "bell", shine=False)], (0, 60), "bell", 11, 30)
    out = hoofed(c, "#a87c5f", side_ears(c, "#d9a68f", 60, -40, 56, 32, 0), snout_w=136)
    return ant + out[:1] + [bell] + out[1:]


@art
def reindeer():
    c, a = "#a9744c", "#e9cfa4"
    ant = [sway([tube([(s * 22, -34), (s * 48, -46)], a, 10, "branch"),
                 tube([(s * 12, -20), (s * -8, -48)], a, 10, "branch"),
                 tube([(0, 0), (s * 20, -30), (s * 26, -78)], a, 12, "antler")],
                (s * 34, -100), "antler", 3, 45, 0.2) for s in (-1, 1)]
    red = act([flat(14, 10, (-7, -9), "#ffffff", "shine", 0, 75), ell(38, 34, (0, 0), "#f23c3c", "nose", rim=4),
               flat(74, 70, (0, 0), "#ff6b5e", "glow", 0, 28)], (0, 32), "red nose",
              s=[(0, 100, 100), (22, 100, 100), (34, 122, 122), (45, 100, 100), (57, 122, 122), (68, 100, 100),
                 (FRAMES, 100, 100)])
    collar = [flat(18, 18, (x, y), "#ffd04d", "bell") for x, y in [(-30, 58), (0, 64), (30, 58)]] + \
             [line([(-52, 48), (0, 66), (52, 48)], "#d93a46", 14, "collar")]
    out = hoofed(c, "#f0dcc0", side_ears(c, "#f0b8a8", 58, -42, 58, 32, -4))
    return [head([red], (0, -34), 4)] + ant + out[:1] + collar + out[1:]


@art
def yak():
    c, h = "#8a5a40", "#efe0c4"
    horns = [horn(s, [(0, 0), (34, 2), (54, -24), (50, -58)], h, 18, (58, -84)) for s in (-1, 1)]
    fringe = mane(dark(c, .18), [(-46, -92, 44), (46, -92, 44), (-24, -100, 48), (24, -100, 48), (0, -96, 54)], 7)
    skirt = [sway([ell(38, 66, (0, 20), dark(c, .12), "lock", shine=False)], (x, 104), "coat", 6, 30, i * .12)
             for i, x in enumerate((-72, -44, -16, 16, 44, 72))]
    return fringe + hoofed(c, "#d9b394", side_ears(c, "#d9a68f", 60, -40, 54, 30, 14), snout_w=126,
                           extra=skirt) + horns


@art
def rhino():
    c = "#a3abb8"
    hornp = [hull([(-19, 8), (-8, -26), (4, -62), (16, -24), (21, 8)], "#f1e6d2", "horn", 4, 0.12, (2,)),
             ]
    small = hull([(-12, -26), (0, -56), (12, -26)], "#f1e6d2", "small horn", 4, 0.1, (1,))
    face = [act(hornp, (0, 24), "horn", r=flick(0, 7, 30)), small]
    ears = [act([ell(16, 26, (0, -14), "#e9b7bd", "inner", rim=0, shine=False),
                 ell(34, 46, (0, -14), c, "outer", shine=False)], (s * 64, -66), "ear",
                r=flick(s * 22, s * 16, 30 if s < 0 else 50)) for s in (-1, 1)]
    items = face + [mouth(66, 48, 10, "#5b6270")] + nostrils(50, 32, "#6b7280") + \
        [ell(142, 80, (0, 46), lite(c, .18), "muzzle", rim=4)] + eyes(56, -22) + blush(76, 10) + \
        [ell(178, 158, (0, 0), c, "head")] + ears
    return [head(items)] + arms(c, None, 62, 62, 40, 60, 0) + feet(c, 42, 146, 58, 32) + \
        [ell(104, 80, (0, 98), lite(c, .3), "belly", rim=0), ell(172, 124, (0, 88), c, "body")]


@art
def hippo():
    c = "#a88bc4"
    teeth = [flat(18, 22, (s * 30, 66), "#ffffff", "tooth") for s in (-1, 1)]
    ears = [act([ell(16, 16, (0, 0), "#f3b6cf", "inner", rim=0, shine=False), ell(36, 36, (0, 0), c, "outer", shine=False)],
                (s * 66, -76), "ear", r=flick(0, s * 24, 30 if s < 0 else 50),
                s=[(0, 100, 100), (30, 100, 100), (36, 84, 112), (42, 104, 96), (50, 100, 100), (FRAMES, 100, 100)])
            for s in (-1, 1)]
    muzzle = act([flat(18, 14, (s * 34, -22), "#6d4f8a", "nostril") for s in (-1, 1)] +
                 [ell(174, 92, (0, 0), lite(c, .22), "muzzle")], (0, 34), "muzzle",
                 s=[(0, 100, 100), (28, 100, 100), (36, 104, 92), (46, 98, 106), (56, 100, 100), (FRAMES, 100, 100)],
                 )
    items = [mouth(48, 96, 14, "#6d4f8a", 6), muzzle] + teeth + eyes(42, -44) + [ell(168, 150, (0, -12), c, "head")] + ears
    return [head(items, (0, -22))] + arms(c, None, 64, 66, 38, 54, 1) + feet(c, 44, 148, 60, 32) + \
        [ell(116, 84, (0, 100), "#e3cdf0", "belly", rim=0), ell(180, 126, (0, 90), c, "body")]
