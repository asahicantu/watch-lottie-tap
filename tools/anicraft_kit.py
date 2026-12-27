"""Drawing parts for the AniCraft versions of the critters.

Used by gen_anicraft.py only: gen_critters.py and the app never import this.
Same conventions as critter_parts: the origin is the middle of the critter,
y points down, and lists are drawn front to back.
"""

import critter_parts
from critter_parts import FRAMES, IRIS_COLOR, wiggle
from lottie_bounds import bounds
from lottie_kit import (
    animated, ellipse, filled, group, outlined, path, transform,
)

ART = {}          # name -> function returning the parts of a redrawn critter


def art(fn):
    ART[fn.__name__] = fn
    return fn


# ---- colour --------------------------------------------------------------- #

def mix(a, b, t):
    pa, pb = ([int(c.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)] for c in (a, b))
    return "#" + "".join("%02x" % int(x + (y - x) * t + 0.5) for x, y in zip(pa, pb))


def dark(c, t=0.28):
    return mix(c, "#1a1020", t)


def lite(c, t=0.3):
    return mix(c, "#ffffff", t)


def rim_of(c):
    """A contour that shows on the watch's black: pale round a dark coat."""
    return lite(c, 0.38) if critter_parts._lum(c) < 0.32 else dark(c, 0.34)


# ---- shapes ---------------------------------------------------------------- #

def flat(w, h, pos, c, name="mark", rot=0, op=100):
    return filled(ellipse(w, h), c, transform(pos=pos, rotation=rot, opacity=op),
                  name=name)


def ell(w, h, pos, c, name="body", rot=0, rim=5, shine=True):
    items = []
    if shine:
        items.append(flat(w * 0.42, h * 0.2, (-w * 0.16, -h * 0.31), "#ffffff",
                          "shine", -12, 20))
    items.append(filled(ellipse(w, h), c, name="fill"))
    if rim:
        items.append(filled(ellipse(w + 2 * rim, h + 2 * rim), rim_of(c), name="rim"))
    return group(items, transform(pos=pos, rotation=rot), name=name)


def curve(pts, closed=True, k=0.2, corners=()):
    """A smooth path through the points, sharp at the indexes in `corners`."""
    n, tans = len(pts), []
    for i in range(n):
        if i in corners or (not closed and i in (0, n - 1)):
            tans.append(((0, 0), (0, 0)))
            continue
        (px, py), (nx, ny) = pts[i - 1], pts[(i + 1) % n]
        x, y = (nx - px) * k, (ny - py) * k
        tans.append(((-x, -y), (x, y)))
    return path(pts, closed, tans)


def hull(pts, c, name="body", rim=5, k=0.2, corners=(), pos=(0, 0), rot=0):
    items = [filled(curve(pts, True, k, corners), c, name="fill")]
    if rim:
        items.append(outlined(curve(pts, True, k, corners), rim_of(c), rim * 2,
                              name="rim"))
    return group(items, transform(pos=pos, rotation=rot), name=name)


def line(pts, c, w=6, name="line", k=0.2, corners=(), op=100):
    return outlined(curve(pts, False, k, corners), c, w, transform(opacity=op), name)


def tube(pts, c, w, name="limb", rim=4, k=0.2):
    """A thick rounded line with a contour: legs, necks, tails."""
    return group([line(pts, c, w, "fill", k), line(pts, rim_of(c), w + 2 * rim, "rim", k)],
                 name=name)


# ---- motion ----------------------------------------------------------------- #

def sway(items, pos, name, amp=6, period=30, phase=0.0, base=0):
    return group(items, wiggle(pos, base, amp, period, phase), name=name)


def act(items, pos, name, r=None, s=None, p=None):
    """Posed keys: r [(frame, degrees)], s [(frame, sx, sy)], p [(frame, dx, dy)]."""
    return group(items, transform(
        pos=animated([(t, [pos[0] + x, pos[1] + y]) for t, x, y in p]) if p else pos,
        rotation=animated(r) if r else 0,
        scale=animated([(t, [x, y]) for t, x, y in s]) if s else (100, 100)), name=name)


def flick(base, by, at=36):
    """Keys for something that rests, twitches twice, and rests again."""
    return [(0, base), (at, base), (at + 4, base + by), (at + 8, base - by * 0.3),
            (at + 12, base + by * 0.7), (at + 18, base), (FRAMES, base)]


# ---- the face ---------------------------------------------------------------- #

GAZE = [(0, 0, 0), (22, 0, 0), (27, -4, 0.5), (39, -4, 0.5), (45, 4, -1),
        (60, 4, -1), (66, 0, 0), (FRAMES, 0, 0)]


def lively_blink(at=52, shut=15):
    """The house blink, shortly followed by a second one."""
    return animated([(0, [100, 100]), (at, [100, 100]), (at + 3, [106, shut]),
                     (at + 6, [98, 104]), (at + 9, [100, 100]), (at + 12, [106, shut]),
                     (at + 16, [100, 100]), (FRAMES, [100, 100])])


def lively_eye(pos, w=34, h=38, iris=IRIS_COLOR, white="#ffffff", blink_at=52,
               pupil_offset=(0, 2), highlight=True, rim=critter_parts.RIM_COLOR):
    """critter_parts.eye, with a gaze that wanders and some depth in the iris."""
    w, h = critter_parts.eye_size(w, h)
    d = min(w, h) * critter_parts.PUPIL_SPAN
    px, py = pupil_offset
    gaze = []
    if highlight:
        gaze += [flat(d * 0.38, d * 0.38, (px - d * 0.2, py - d * 0.26), "#ffffff", "glint"),
                 flat(d * 0.17, d * 0.17, (px + d * 0.25, py + d * 0.24), "#ffffff", "spark")]
    if critter_parts._lum(iris) > 0.25:
        gaze.append(flat(d * 0.58, d * 0.58, (px, py), IRIS_COLOR, "pupil"))
    gaze += [flat(d * 0.62, d * 0.3, (px, py + d * 0.28), lite(iris, 0.45), "iris light", 0, 55),
             flat(d, d, (px, py), iris, "iris")]
    items = [act(gaze, (0, 0), "gaze", p=GAZE),
             flat(w, h, (0, 0), white, "white")]
    if rim:
        items.append(flat(w + critter_parts.EYE_RIM, h + critter_parts.EYE_RIM,
                          (0, 0), rim, "rim"))
    return group(items, transform(pos=pos, scale=lively_blink(min(blink_at, 60))), name="eye")


def eyes(dx=42, y=-14, w=32, h=36, iris=IRIS_COLOR, blink_at=52, rim=critter_parts.RIM_COLOR):
    return [lively_eye((-dx, y), w, h, iris=iris, blink_at=blink_at, rim=rim),
            lively_eye((dx, y), w, h, iris=iris, blink_at=blink_at, rim=rim)]


def blush(dx=74, y=26, c="#ff7f8f", w=30, h=18):
    return [flat(w, h, (s * dx, y), c, "cheek", 0, 50) for s in (-1, 1)]


SNIFF = [(0, 100, 100), (28, 100, 100), (32, 112, 88), (36, 96, 106), (40, 110, 90),
         (46, 100, 100), (FRAMES, 100, 100)]
GRIN = [(0, 100, 100), (40, 100, 100), (50, 118, 128), (64, 118, 128), (74, 100, 100),
        (FRAMES, 100, 100)]


def nose(y=16, w=30, h=20, c="#3a2a2a"):
    tri = [(-w / 2.0, -h / 2.0), (w / 2.0, -h / 2.0), (0, h / 2.0)]
    return act([flat(w * 0.4, h * 0.26, (-w * 0.12, -h * 0.34), "#ffffff", "shine", 0, 65),
                filled(path(tri), c, name="fill"), outlined(path(tri), c, 9, name="round")],
               (0, y), "nose", s=SNIFF)


def mouth(y=34, w=44, d=13, c="#5a3b2e", lw=5):
    """The two little arcs under an animal's nose."""
    a = d * 1.35
    return act([outlined(path([(-w / 2.0, 0), (0, 0), (w / 2.0, 0)], False,
                              [((0, 0), (0, a)), ((-2, a), (2, a)), ((0, a), (0, 0))]),
                         c, lw, name="line")], (0, y), "mouth", s=GRIN)


def grin(y=40, w=50, d=18, c="#5a3b2e", tongue="#ef7f8c"):
    """An open, laughing mouth."""
    return act([flat(w * 0.46, d * 0.7, (0, d * 0.82), tongue, "tongue"),
                filled(path([(-w / 2.0, 0), (w / 2.0, 0)], True,
                            [((0, d * 1.5), (w * 0.2, 3)), ((-w * 0.2, 3), (0, d * 1.5))]),
                       c, name="fill")], (0, y), "mouth", s=GRIN)


def whiskers(dx=48, y=30, c="#ffffff", length=52):
    return [sway([line([(0, 0), (s * length, -9)], c, 3.5, "hair"),
                  line([(0, 9), (s * length, 12)], c, 3.5, "hair")],
                 (s * dx, y), "whiskers", 4, 22, 0.5 if s < 0 else 0) for s in (-1, 1)]


# ---- ears -------------------------------------------------------------------- #

def round_ears(c, inner, dx=70, y=-64, r=58):
    return [act([ell(r * 0.58, r * 0.58, (0, 2), inner, "inner", rim=0, shine=False),
                 ell(r, r, (0, 0), c, "outer", shine=False)], (s * dx, y), "ear",
                r=flick(0, s * 14, 30 if s < 0 else 50)) for s in (-1, 1)]


def pointy_ears(c, inner, dx=58, y=-52, w=62, h=74, lean=14, tip=None):
    def one(s):
        def tri(k):
            return [(-w * k / 2, 6), (0, -h * k), (w * k / 2, 6)]
        items = [hull(tri(0.55), inner, "inner", 0, 0.1, (1,), (0, -2))]
        if tip:
            items.insert(0, hull([(-w * .17, -h * .66), (0, -h), (w * .17, -h * .66)], tip,
                                 "tip", 0, 0.1, (1,)))
        return act(items + [hull(tri(1), c, "outer", 5, 0.12, (1,))], (s * dx, y), "ear",
                   r=flick(s * lean, s * 13, 30 if s < 0 else 50))
    return [one(-1), one(1)]


def long_ears(c, inner, dx=36, y=-66, w=36, h=104, lean=10):
    return [act([ell(w * 0.5, h * 0.72, (0, -h * 0.46), inner, "inner", rim=0, shine=False),
                 ell(w, h, (0, -h * 0.45), c, "outer", shine=False)], (s * dx, y), "ear",
                r=flick(s * lean, s * 16, 28 if s < 0 else 48)) for s in (-1, 1)]


def side_ears(c, inner, dx=88, y=-32, w=62, h=34, droop=12):
    return [act([ell(w * 0.62, h * 0.5, (s * w * 0.42, 1), inner, "inner", rim=0, shine=False),
                 ell(w, h, (s * w * 0.4, 0), c, "outer", shine=False)], (s * dx, y), "ear",
                r=flick(s * droop, -s * 18, 30 if s < 0 else 50)) for s in (-1, 1)]


# ---- whole bodies -------------------------------------------------------------- #

def head(items, pos=(0, -30), amp=3.5, period=45, phase=0.2):
    return sway(items, pos, "head", amp, period, phase)


def wave_keys(s, up=122, rest=26):
    r = [(0, rest), (22, rest), (30, up), (36, up - 24), (42, up), (48, up - 24),
         (54, up), (64, rest), (FRAMES, rest)]
    return [(t, -s * v) for t, v in r]


def arms(c, paw=None, x=52, y=58, w=32, length=64, wave=1):
    """`wave`: which arm waves hello, 1 right, -1 left, 0 neither."""
    out = []
    for s in (-1, 1):
        items = [ell(w, length, (0, length * 0.42), c, "arm", shine=False)]
        if paw:
            items.insert(0, flat(w * 0.86, w * 0.8, (0, length * 0.72), paw, "paw"))
        out.append(act(items, (s * x, y), "arm", r=wave_keys(s)) if s == wave else
                   sway(items, (s * x, y), "arm", 7, 45, 0.25, -s * 24))
    return out


def feet(c, dx=36, y=146, w=52, h=30, pad=None):
    out = []
    for s in (-1, 1):
        if pad:
            out.append(flat(w * 0.5, h * 0.5, (s * dx, y + 1), pad, "pad"))
        out.append(ell(w, h, (s * dx, y), c, "foot", shine=False))
    return out


def tail(pts, c, w=22, pos=(48, 118), amp=12, period=30, tip=None):
    items = [tube(pts, c, w, "tail")]
    if tip:
        items.insert(0, flat(w * 1.25, w * 1.25, pts[-1], tip, "tip"))
    return sway(items, pos, "tail", amp, period)


def beast(c, belly=None, muzzle=None, ears=(), eye=None, nose_c="#3a2a2a", nose_w=30,
          face=(), marks=(), front=(), back=(), size=(190, 160), snout=(100, 72, 34),
          limb=None, paw=None, wave=1, smile_c="#5a3b2e", cheeks=True, body=(128, 118),
          smile=True):
    """A sitting storybook animal. `face` lies over the head, `marks` under the
    eyes, `front` and `back` before and behind the whole body."""
    belly, limb = belly or lite(c, 0.45), limb or c
    sw, sh, sy = snout
    items = list(face) + ([mouth(sy + 4, sw * 0.44, c=smile_c)] if smile else [])
    items.append(nose(sy - 16, nose_w, nose_w * 0.62, nose_c))
    if muzzle:
        items.append(ell(sw, sh, (0, sy), muzzle, "muzzle", rim=0))
    items += eyes(**(eye or {}))
    items += (blush() if cheeks else []) + list(marks)
    items.append(ell(size[0], size[1], (0, 0), c, "head"))
    return (list(front) + [head(items + list(ears))] + arms(limb, paw, wave=wave)
            + feet(limb, pad=paw)
            + [ell(body[0] * 0.64, body[1] * 0.7, (0, 98), belly, "belly", rim=0, shine=False),
               ell(body[0], body[1], (0, 90), c, "body", shine=False)] + list(back))


FLAP = [(0, 0), (24, 0), (29, 62), (34, 6), (39, 62), (44, 6), (49, 48), (56, 0), (FRAMES, 0)]


def wings(c, tip=None, dx=74, y=10, w=46, h=96, rest=12):
    out = []
    for s in (-1, 1):
        items = [hull([(0, -8), (s * w * 0.8, h * 0.3), (s * w * 0.62, h * 0.84),
                       (s * w * 0.1, h), (-s * w * 0.3, h * 0.5)], c, "wing")]
        if tip:
            items.insert(0, hull([(s * w * 0.62, h * 0.52), (s * w * 0.54, h * 0.82),
                                  (s * w * 0.1, h * 0.95), (0, h * 0.7)], tip, "tip", 0))
        out.append(act(items, (s * dx, y), "wing", r=[(t, -s * (rest + v)) for t, v in FLAP]))
    return out


def beak(y=14, w=40, h=30, c="#ffb02e", tilt=0, x=0):
    """Chirps: the lower half drops open twice."""
    lo = dark(c, 0.22)
    top = hull([(-w / 2.0, 0), (0, -h * 0.42), (w / 2.0, 0), (0, h * 0.62)], c, "upper", 4,
               0.12, (3,))
    low = act([hull([(-w * 0.34, 0), (w * 0.34, 0), (0, h * 0.62)], lo, "lower", 4, 0.1, (2,))],
              (0, 4), "jaw", p=[(0, 0, 0), (26, 0, 0), (30, 0, 11), (35, 0, 0), (40, 0, 11),
                                (46, 0, 0), (FRAMES, 0, 0)])
    return group([top, low], transform(pos=(x, y), rotation=tilt), name="beak")


def bird_feet(c="#f28c28", dx=26, y=112):
    return [group([line([(-13, 14), (0, 0), (13, 14)], c, 8, "toes", corners=(1,)),
                   line([(0, -14), (0, 14)], c, 8, "leg")],
                  transform(pos=(s * dx, y)), name="foot") for s in (-1, 1)]


def bird(c, belly=None, wing=None, tip=None, bill=None, eye=None, face=(), marks=(),
         crest=(), back=(), legs="#f28c28", size=(176, 196), cheeks=True):
    """A round bird, head and body in one egg."""
    w, h = size
    return (list(face) + [bill or beak()] + eyes(**(eye or dict(dx=36, y=-30)))
            + (blush(60, 4) if cheeks else []) + wings(wing or dark(c, 0.14), tip, w * 0.42)
            + list(marks)
            + ([ell(w * 0.68, h * 0.52, (0, h * 0.2), belly, "belly", rim=0, shine=False)]
               if belly else [])
            + [ell(w, h, (0, 0), c, "body")] + list(crest) + bird_feet(legs) + list(back))


def plume(x, y, c, n=3, w=18, h=46, spread=24, amp=8):
    """A crest of rounded feathers, each a beat behind the last."""
    return [sway([hull([(-w * 0.3, 4), (-w / 2.0, -h * 0.6), (0, -h), (w / 2.0, -h * 0.6),
                        (w * 0.3, 4)], c, "feather", 4)],
                 (x + (i - (n - 1) / 2.0) * w * 0.5, y), "crest", amp, 30, i * 0.12,
                 (i - (n - 1) / 2.0) * spread) for i in range(n)]


# ---- life for the critters that keep their drawing --------------------------------- #

def _still(g):
    tr = next(i for i in g["it"] if i["ty"] == "tr")
    return not any(tr[p]["a"] for p in "psro")


def enliven(parts):
    """Sniffing noses and grinning mouths, wherever a critter has a still one."""
    keys = {"nose": SNIFF, "snout": SNIFF, "smile": GRIN, "mouth": GRIN, "grin": GRIN}
    out = []
    for g in parts:
        k = keys.get(g["nm"])
        if k and _still(g):
            x0, y0, x1, y1 = bounds([group([g])], 0)
            c = ((x0 + x1) / 2.0, (y0 + y1) / 2.0)
            g = group([g], transform(pos=c, anchor=c, scale=animated(
                [(t, [x, y]) for t, x, y in k])), name=g["nm"])
        out.append(g)
    return out


def contour(parts, names, rim=4):
    """Give the named shapes of an app drawing the contour the redraws have."""
    def walk(g):
        items = [walk(i) if i["ty"] == "gr" else i for i in g["it"]]
        paint = next((i for i in items if i["ty"] == "fl"), None)
        if g["nm"] in names and paint:
            shape, tr = items[0], items[-1]
            c = "#" + "".join("%02x" % int(v * 255 + 0.5) for v in paint["c"]["k"][:3])
            return group([group([shape, paint], name="fill"),
                          outlined(shape, rim_of(c), rim * 2, name="rim")], tr, g["nm"])
        return dict(g, it=items)
    return [walk(g) for g in parts]


KEEP = {          # app drawings that stay, and which of their shapes get a contour
    "duck": ("head_shade", "feather", "bill_under", "lower-bill"),
    "octopus": ("mantle",), "squid": ("mantle", "blade"),
    "flamingo": ("body", "head", "tail-feathers"),
    "snake": ("head",), "chameleon": ("head", "casque", "body"),
    "bat": ("head", "ear", "outer"),
    "butterfly": ("abdomen", "thorax", "head"),
}


def idle(amp=9.0, period=48.0, rot=3.5, pop=True):
    """The house bob, opening with a squash and hop, then a squash and stretch on
    each bounce. It starts and ends at full size, so the loop has no jump."""
    tr = _house_bob(amp, period, rot, pop)
    tr["s"] = animated([(0, [100, 100]), (5, [107, 91]), (11, [94, 108]), (17, [103, 97]),
                        (23, [100, 100]), (34, [98, 102.5]), (56, [103, 97]), (79, [98, 102.5]),
                        (FRAMES, [100, 100])])
    return tr


_house_bob = critter_parts.bob_transform
critter_parts.bob_transform = idle
critter_parts.eye = lively_eye
