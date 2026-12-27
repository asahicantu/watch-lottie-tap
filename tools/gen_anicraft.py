"""Builds an editable AniCraft document for each critter, through AniCraft's MCP server.

Run:  python tools/gen_anicraft.py                 every critter that has no file yet
      python tools/gen_anicraft.py fox duck        just these
      python tools/gen_anicraft.py fox --force     rebuild, DISCARDING edits made by hand
      python tools/gen_anicraft.py --check         self-check of the motion maths
Out:  tools/anicraft/<critter>.anicraft

The drawing comes from anicraft_art_*.py when the critter was redrawn there, or
else from critters/<name>.py with livelier eyes, nose and mouth. gen_critters.py
writes the app's Lottie from the same drawings, through lottie() below, so an
edit made by hand in AniCraft does not reach the app. The motion is cleaned up:
  * a sway has keys only at its extremes, eased as a sine, instead of 8 samples
    a cycle that each ease to a stop
  * sways do a whole number of cycles in the 90 frames, so the loop has no jump
  * hand-posed keys keep their values but no longer stall halfway through a move

Document layout: the main timeline holds the opening hop and idle bob; the critter
symbol has one named layer per part; every moving part is a symbol of its own,
shared when two parts are identical (edit one eye and both change).
"""

import argparse
import json
import math
import os
import subprocess
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS)

import lottie_kit  # noqa: E402

# Remember what each sway was asked to be before lottie_kit samples it. This has
# to happen before critter_parts and the animals import the name.
_sampled = lottie_kit.oscillate


def _oscillate(frames, base, amp, period, phase=0.0, steps=8):
    prop = _sampled(frames, base, amp, period, phase, steps)
    prop["sine"] = (base, amp, period, phase)
    return prop


lottie_kit.oscillate = _oscillate

import critter_parts  # noqa: E402
import critters  # noqa: E402
from lottie_bounds import IDENTITY, m_apply, m_mul, transform_at  # noqa: E402

_bob = critter_parts.bob_transform


def _bob_transform(amp=9.0, period=48.0, rot=3.5, pop=True):
    tr = _bob(amp, period, rot, pop)
    tr["p"]["sine_y"] = (0.0, amp, period, 0.0)
    return tr


critter_parts.bob_transform = _bob_transform

# After the patches above, so every part drawn below carries them. The kit swaps
# in its own eye and idle, which the animals then bind when they are loaded.
import anicraft_kit  # noqa: E402
import anicraft_art_mammals  # noqa: E402,F401
import anicraft_art_more  # noqa: E402,F401
import anicraft_art_others  # noqa: E402,F401

FRAMES = critter_parts.FRAMES
LAST = FRAMES - 1
OUT_DIR = os.path.join(TOOLS, "anicraft")
EXE = os.environ.get("ANICRAFT_CLI",
                     r"C:\Program Files\ArtCraft\AniCraft\anicraft-cli.exe")
FLAT = [0.364, 0.0, 0.636, 1.0]    # half a sine wave, extreme to extreme


# --------------------------------------------------------------------------- #
# motion: every track becomes [(frame, value, bezier to the next key), ...]
# --------------------------------------------------------------------------- #

def _track(points):
    """points: [(frame, value, slope per frame)], on whole frames."""
    out = []
    for i, (t, v, m) in enumerate(points):
        bez = None
        if i < len(points) - 1:
            t1, v1, m1 = points[i + 1]
            dv = v1 - v
            if abs(dv) > 1e-6:
                if abs(m) < 1e-9 and abs(m1) < 1e-9:
                    bez = FLAT
                else:
                    k = (t1 - t) / 3.0 / dv
                    bez = [1 / 3.0, m * k, 2 / 3.0, 1 - m1 * k]
        out.append((t, v, bez))
    return out


def sine_track(base, amp, period, phase):
    cycles = max(1, int(FRAMES / period + 0.5))
    w = 2 * math.pi * cycles / FRAMES

    def at(t):
        a = w * t + 2 * math.pi * phase
        return (t, base + amp * math.sin(a), amp * w * math.cos(a))

    points = {0: at(0), LAST: at(LAST)}
    half = FRAMES / cycles / 2.0
    k = math.ceil(2 * phase - 0.5)
    while True:
        t = half * (k + 0.5 - 2 * phase)
        frame = int(t + 0.5)
        if frame > LAST:
            break
        points[frame] = (frame, base + amp * (1 if k % 2 == 0 else -1), 0.0)
        k += 1
    return _track([points[f] for f in sorted(points)])


def pose_track(keys):
    """keys: [(frame, value)]. Monotone cubic: flat at extremes, flowing through."""
    by_frame = {int(t + 0.5): float(v) for t, v in keys}
    ts = sorted(by_frame)
    vs = [by_frame[t] for t in ts]
    d = [(vs[i + 1] - vs[i]) / (ts[i + 1] - ts[i]) for i in range(len(ts) - 1)]

    def slope(a, b):
        return 0.0 if a * b <= 0 else 2 * a * b / (a + b)

    ends = slope(d[-1], d[0]) if abs(vs[0] - vs[-1]) < 1e-6 else 0.0
    ms = [ends] + [slope(a, b) for a, b in zip(d, d[1:])] + [ends]
    points = list(zip(ts, vs, ms))
    if ts[-1] > LAST:            # the last visible frame is one before the loop
        (t0, v0, m0), (t1, v1, m1) = points[-2:]
        h, u = t1 - t0, (LAST - t0) / float(t1 - t0)
        v = ((2*u**3 - 3*u*u + 1) * v0 + (u**3 - 2*u*u + u) * h * m0
             + (3*u*u - 2*u**3) * v1 + (u**3 - u*u) * h * m1)
        m = ((6*u*u - 6*u) * (v0 - v1) / h + (3*u*u - 4*u + 1) * m0
             + (3*u*u - 2*u) * m1)
        points = points[:-1] + ([(LAST, v, m)] if t0 < LAST else [])
    return _track(points)


def tracks(prop):
    """One track per axis of an animated Lottie property."""
    if "sine" in prop:
        return [sine_track(*prop["sine"])]
    axes = [pose_track([(k["t"], k["s"][i]) for k in prop["k"]])
            for i in range(len(prop["k"][0]["s"]))]
    if "sine_y" in prop:
        axes[1] = sine_track(*prop["sine_y"])
    return axes


# --------------------------------------------------------------------------- #
# reading the critter tree
# --------------------------------------------------------------------------- #

def tr_of(g):
    return next(i for i in g["it"] if i["ty"] == "tr")


def kids(g):
    return [i for i in g["it"] if i["ty"] == "gr"]


def animated(g):
    return any(tr_of(g)[p]["a"] for p in "pasro")


def moves(g):
    return animated(g) or any(moves(k) for k in kids(g))


def _negate(prop, axis, sine):
    """Flip the sign of one axis of a Lottie property, still or keyed."""
    if prop["a"]:
        for k in prop["k"]:
            k["s"][axis] = -k["s"][axis]
        if sine in prop:
            base, amp, period, phase = prop[sine]
            prop[sine] = (-base, -amp, period, phase)
    elif isinstance(prop["k"], list):
        prop["k"][axis] = -prop["k"][axis]
    else:
        prop["k"] = -prop["k"]


def unmirror(g, flip=False):
    """Draw mirrored parts mirrored, in place of a scale of -100.

    AniCraft reads a mirrored instance as half a turn plus a vertical flip, so
    negative scale keys would mirror it twice.
    """
    tr = tr_of(g)
    if flip:
        _negate(tr["p"], 0, "sine_x")
        _negate(tr["a"], 0, "sine_x")
        _negate(tr["r"], 0, "sine")
    s = tr["s"]
    first = s["k"][0]["s"] if s["a"] else s["k"]
    assert first[1] >= 0, "only left-right mirroring is handled"
    if first[0] < 0:
        _negate(s, 0, "sine")
        flip = not flip
    for item in g["it"]:
        if item["ty"] == "gr":
            unmirror(item, flip)
        elif flip and item["ty"] == "sh":
            b = item["ks"]["k"]
            for name in "vio":
                b[name] = [[-x, y] for x, y in b[name]]
        elif flip and item["ty"] in ("el", "rc"):
            _negate(item["p"], 0, "sine")


def _verts(s):
    """A Lottie shape as [(vertex, in-handle, out-handle)], closed?"""
    if s["ty"] == "sh":
        b = s["ks"]["k"]
        return [(v, [v[0] + i[0], v[1] + i[1]], [v[0] + o[0], v[1] + o[1]])
                for v, i, o in zip(b["v"], b["i"], b["o"])], b["c"]
    (w, h), (cx, cy) = s["s"]["k"], s["p"]["k"]
    w, h = w / 2.0, h / 2.0
    if s["ty"] == "el":
        r, rx, ry = 1.0, w, h
    else:
        rx = ry = min(s["r"]["k"], w, h)
    k = 0.5522848
    out = []
    # corners clockwise from the top right; an ellipse is a rect that is all corner
    for sx, sy in ((1, -1), (1, 1), (-1, 1), (-1, -1)):
        px, py = cx + sx * w, cy + sy * h
        a = ([px - sx * rx, py], [px - sx * rx * (1 - k), py])
        b = ([px, py - sy * ry], [px, py - sy * ry * (1 - k)])
        if sx * sy > 0:
            a, b = b, a
        if rx <= 0 or ry <= 0:
            out.append(([px, py],) * 3)
        else:
            out += [(a[0], a[0], a[1]), (b[0], b[1], b[0])]
    # where two corners meet in one point, keep one anchor with both handles
    merged = []
    for v in out:
        if merged and math.dist(merged[-1][0], v[0]) < 1e-6:
            merged[-1] = (v[0], merged[-1][1], v[2])
        else:
            merged.append(v)
    if len(merged) > 1 and math.dist(merged[0][0], merged[-1][0]) < 1e-6:
        merged[0] = (merged[0][0], merged.pop()[1], merged[0][2])
    return merged, True


def svg_path(shape, m):
    verts, closed = _verts(shape)
    pts = [[m_apply(m, p) for p in v] for v in verts]
    n = lambda p: "%.4f %.4f" % (p[0], p[1])
    d = ["M" + n(pts[0][0])]
    for a, b in zip(pts, pts[1:] + (pts[:1] if closed else [])):
        if math.dist(a[0], a[2]) < 1e-6 and math.dist(b[0], b[1]) < 1e-6:
            d.append("L" + n(b[0]))
        else:
            d.append("C%s %s %s" % (n(a[2]), n(b[1]), n(b[0])))
    return " ".join(d) + (" Z" if closed else "")


def leaves(g, m, opacity):
    """draw.path params for a still group, bottom first."""
    out = []
    tr = tr_of(g)
    m = m_mul(m, transform_at(tr, 0))
    opacity *= tr["o"]["k"] / 100.0
    for item in reversed(g["it"]):
        if item["ty"] == "gr":
            out += leaves(item, m, opacity)
    shapes = [i for i in g["it"] if i["ty"] in ("el", "rc", "sh")]
    for paint in [i for i in g["it"] if i["ty"] in ("fl", "st")]:
        assert len(shapes) == 1, "one shape per painted group"
        color = "#" + "".join("%02x" % int(c * 255 + 0.5)
                              for c in paint["c"]["k"][:3] + [opacity])
        p = {"d": svg_path(shapes[0], m), "object": True,
             "fill": None, "stroke": None}
        if paint["ty"] == "fl":
            p["fill"] = color
            if not p["d"].endswith("Z"):
                p["d"] += " Z"       # Lottie fills an open path as if closed
        else:
            p.update(stroke=color, cap="round", join="round",
                     stroke_width=paint["w"]["k"]
                     * math.sqrt(abs(m[0] * m[3] - m[1] * m[2])))
        out.append(p)
    return out


# --------------------------------------------------------------------------- #
# AniCraft over MCP
# --------------------------------------------------------------------------- #

class AniCraft:
    def __init__(self, root):
        self.proc = subprocess.Popen(
            [EXE, "mcp", "--automation-read-root", root,
             "--automation-write-root", root],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            text=True, encoding="utf-8")
        self.id = 0
        self._rpc("initialize", {
            "protocolVersion": "2024-11-05", "capabilities": {},
            "clientInfo": {"name": "gen_anicraft", "version": "1"}})
        self._send({"method": "notifications/initialized"})

    def _send(self, msg):
        self.proc.stdin.write(json.dumps(dict(msg, jsonrpc="2.0")) + "\n")
        self.proc.stdin.flush()

    def _rpc(self, method, params):
        self.id += 1
        self._send({"id": self.id, "method": method, "params": params})
        while True:
            line = self.proc.stdout.readline()
            if not line:
                raise RuntimeError("AniCraft closed the connection")
            reply = json.loads(line)
            if reply.get("id") == self.id:
                break
        if "error" in reply:
            raise RuntimeError("%s: %s" % (method, reply["error"]))
        return reply["result"]

    def run(self, command, **params):
        reply = self._rpc("tools/call", {
            "name": "anicraft_run",
            "arguments": {"command": command, "params": params}})
        text = reply["content"][0]["text"]
        if reply.get("isError"):
            raise RuntimeError("%s %s: %s" % (command, params, text))
        return json.loads(text)["result"]

    def close(self):
        self.proc.stdin.close()
        self.proc.wait()


class Builder:
    def __init__(self, app):
        self.app, self.run = app, app.run
        self.symbols = {}        # content -> symbol id, so twins are shared
        self.names = set()
        self.titles = {}         # symbol id -> its Library name

    def _unique(self, name):
        n, out = 2, name
        while out.lower() in self.names:
            out, n = "%s %d" % (name, n), n + 1
        self.names.add(out.lower())
        return out

    def symbol(self, name, g, opacity):
        """The Library symbol for a group's contents (not its own transform)."""
        ax, ay = tr_of(g)["a"]["k"]
        base = (1.0, 0.0, 0.0, 1.0, -ax, -ay)
        key = json.dumps([base, opacity, [i for i in g["it"] if i["ty"] != "tr"]])
        if key in self.symbols:
            sym = self.symbols[key]
            for side in (" left", " right"):
                if self.titles[sym].endswith(side):      # now it serves both
                    self.titles[sym] = self._unique(self.titles[sym][:-len(side)])
                    self.run("library.rename", symbol=sym, name=self.titles[sym])
            return sym

        # A part that only turns around one shape: that shape is its one layer
        parts = kids(g) or [{"ty": "gr", "nm": g["nm"], "it":
                             [i for i in g["it"] if i["ty"] != "tr"]
                             + [lottie_kit.transform()]}]
        rows = []                # [label, still parts] or [label, moving part, symbol]
        for part, label in zip(parts, labels(parts, base)):
            if moves(part):
                tr = tr_of(part)
                op = opacity * (1.0 if tr["o"]["a"] else tr["o"]["k"] / 100.0)
                rows.append([label, part, self.symbol(label, part, op)])
            elif rows and len(rows[-1]) == 2 and rows[-1][0] == label:
                rows[-1][1].append(part)
            else:
                rows.append([label, [part]])

        # a symbol starts from something selected; a throwaway square will do
        self.run("draw.rect", x=-5, y=-5, w=10, h=10, fill="#000000",
                 stroke=None, object=True)
        self.run("edit.select_all")
        title = self._unique(name)
        sym = self.run("modify.convert_to_symbol", name=title)["symbol"]
        self.titles[sym] = title
        self.run("edit.select_all")
        self.run("edit.delete")
        self.run("symbol.edit", symbol=sym)
        self.run("edit.select_all")
        self.run("edit.delete")

        used, movers = {}, []
        for i, row in enumerate(reversed(rows)):
            label = row[0]
            used[label] = used.get(label, 0) + 1
            if used[label] > 1:
                label = "%s %d" % (label, used[label])
            if i:
                layer = self.run("layer.new", name=label)["layer"]
            else:
                layer = self.run("doc.info")["layer"]
                self.run("layer.rename", layer=layer, name=label)
            if len(row) == 2:
                for part in reversed(row[1]):
                    for p in leaves(part, base, opacity):
                        self.run("draw.path", **p)
            else:
                self.place(row[2], tr_of(row[1]), base[4:], 1.0)
                movers.append((layer, tr_of(row[1])))
        if movers:
            self.run("timeline.insert_frame", all_layers=True, frame=0, count=LAST)
        for layer, tr in movers:
            self.animate(layer, tr, base[4:], 1.0)
        self.run("symbol.exit", all=True)
        self.symbols[key] = sym
        return sym

    def place(self, sym, tr, offset, scale):
        self.run("library.place", symbol=sym, x=0, y=0)
        first = lambda p: p["k"][0]["s"] if p["a"] else (
            p["k"] if isinstance(p["k"], list) else [p["k"]])
        x, y = first(tr["p"])
        sx, sy = first(tr["s"])
        self.run("element.set_transform", x=offset[0] + scale * x,
                 y=offset[1] + scale * y,
                 # a part that starts at nothing gets its size from its keys
                 sx=scale * sx / 100.0 or 1.0, sy=scale * sy / 100.0 or 1.0,
                 rotation=first(tr["r"])[0])

    def animate(self, layer, tr, offset, scale):
        plan = []
        for prop, names, factor in (("p", ("x", "y"), scale), ("r", ("rotation",), 1),
                                    ("s", ("scale_x", "scale_y"), scale),
                                    ("o", ("alpha",), 1)):
            if tr[prop]["a"]:
                for axis, (name, track) in enumerate(zip(names, tracks(tr[prop]))):
                    if len({round(v, 6) for _, v, _ in track}) > 1:
                        shift = offset[axis] if prop == "p" else 0
                        plan.append((name, factor, shift, track))
        if not plan:
            return
        self.run("timeline.create_motion_tween", layer=layer, frame=0)
        for name, factor, shift, track in plan:
            for t, v, _ in track:
                self.run("motion.set_key", layer=layer, frame=t, property=name,
                         value=shift + factor * v)
            for t, _, bez in track:
                if bez:
                    self.run("motion.set_ease", layer=layer, frame=t,
                             property=name, easing={"bezier": bez})

    def critter(self, name, anim):
        fit = anim["layers"][0]["shapes"][0]
        root = kids(fit)[0]
        self.run("file.new", width=anim["w"], height=anim["h"], fps=anim["fr"],
                 confirm=True)
        # the watch screen is black; exports stay transparent
        self.run("doc.set_stage", background="#000000")
        sym = self.symbol(name, root, 1.0)
        layer = self.run("doc.info")["layer"]
        self.run("layer.rename", layer=layer, name="idle (hop + bob)")
        ftr = tr_of(fit)
        scale = ftr["s"]["k"][0] / 100.0
        offset = [lottie_kit.CENTER + v for v in ftr["p"]["k"]]
        self.place(sym, tr_of(root), offset, scale)
        self.run("timeline.insert_frame", all_layers=True, frame=0, count=LAST)
        self.animate(layer, tr_of(root), offset, scale)
        self.run("edit.deselect")


def labels(parts, base):
    """Readable layer names; a mirrored pair is told apart by side."""
    names = [p["nm"].replace("_", " ").replace("-", " ") for p in parts]
    out = []
    for part, name in zip(parts, names):
        if names.count(name) == 2:
            xs = []

            def centre(g, m):
                m = m_mul(m, transform_at(tr_of(g), 0))
                for i in g["it"]:
                    if i["ty"] == "gr":
                        centre(i, m)
                    elif i["ty"] in ("el", "rc", "sh"):
                        xs.extend(m_apply(m, v[0])[0] for v in _verts(i)[0])

            centre(part, base)
            mid = (min(xs) + max(xs)) / 2.0
            if abs(mid) > 3:
                name += " left" if mid < 0 else " right"
        out.append(name)
    return out


# --------------------------------------------------------------------------- #

def build(name):
    # a part can be used twice in one drawing; unmirror must not flip it twice
    drawn = anicraft_kit.ART.get(name)
    parts = drawn() if drawn else anicraft_kit.contour(
        anicraft_kit.enliven(critters.load(name)()), anicraft_kit.KEEP.get(name, ()))
    anim = _unshared(critter_parts.critter(name, parts))
    unmirror(anim["layers"][0]["shapes"][0])
    return anim


def _unshared(o):
    if isinstance(o, dict):
        return {k: _unshared(v) for k, v in o.items()}
    return [_unshared(v) for v in o] if isinstance(o, list) else o


def smoothed(anim):
    """The same cleaned-up motion as Lottie, to compare AniCraft's frames with."""
    def fix(o):
        if isinstance(o, list):
            return [fix(i) for i in o]
        if not isinstance(o, dict):
            return o
        if o.get("a") != 1:
            return {k: fix(v) for k, v in o.items()}
        axes = tracks(o)

        def sample(track, f):
            return next((v for t, v, _ in track if t == f), None) \
                if any(t == f for t, _, _ in track) else _ease(track, f)
        return {"a": 1, "k": [{"t": f, "s": [sample(a, f) for a in axes],
                               "i": {"x": [1], "y": [1]}, "o": {"x": [0], "y": [0]}}
                              for f in range(FRAMES)]}
    return fix(anim)


def lottie(name):
    """The critter as the Lottie file the app plays, with the cleaned-up motion."""
    return _compact(build(name))


def _compact(o):
    if isinstance(o, list):
        return [_compact(i) for i in o]
    if isinstance(o, float):
        return round(o, 3)
    if not isinstance(o, dict):
        return o
    if o.get("a") != 1:
        return {k: _compact(v) for k, v in o.items()}
    axes = tracks(o)
    moving = [a for a in axes if any(abs(v - a[0][1]) > 1e-6 for _, v, _ in a)]
    if not moving:
        return {"a": 0, "k": _compact([a[0][1] for a in axes] if len(axes) > 1 else axes[0][0][1])}
    lead = moving[0]
    if all([(t, b) for t, _, b in a] == [(t, b) for t, _, b in lead] for a in moving):
        still = [a[0][1] for a in axes]
        keys = [(t, [a[i][1] if a in moving else v for a, v in zip(axes, still)], b)
                for i, (t, _, b) in enumerate(lead)]
    else:       # lottie-android eases every axis of a key alike, so spell these out
        keys = [(f, [_ease(a, f) for a in axes], None) for f in range(FRAMES)]
    out = []
    for t, v, b in keys:
        b = b or [0, 0, 1, 1]
        out.append({"t": t, "s": v, "o": {"x": [b[0]], "y": [b[1]]},
                    "i": {"x": [b[2]], "y": [b[3]]}})
    return {"a": 1, "k": _compact(out)}


def _ease(track, f):
    for (t0, v0, bez), (t1, v1, _) in zip(track, track[1:]):
        if t0 <= f <= t1:
            if not bez:
                return v0
            x, lo, hi = (f - t0) / float(t1 - t0), 0.0, 1.0
            cubic = lambda a, b, u: 3*a*u*(1-u)**2 + 3*b*u*u*(1-u) + u**3
            for _ in range(40):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if cubic(bez[0], bez[2], mid) < x else (lo, mid)
            return v0 + (v1 - v0) * cubic(bez[1], bez[3], lo)
    return track[-1][1]


def check():
    for period in (4, 5, 6, 7, 15, 24, 26, 30, 48, 76, 96):
        for phase in (0, 0.12, 0.25, 0.5, 0.75, 0.9, 1.3):
            tr = sine_track(10, 8, period, phase)
            cycles = max(1, int(FRAMES / period + 0.5))
            assert tr[0][0] == 0 and tr[-1][0] == LAST
            assert all(2 - 1e-6 <= v <= 18 + 1e-6 for _, v, _ in tr)
            if cycles <= 6:      # fast wings are rounded to whole frames
                for f in range(FRAMES):
                    want = 10 + 8 * math.sin(2 * math.pi * (f * cycles / FRAMES + phase))
                    assert abs(_ease(tr, f) - want) < 1.0, (period, phase, f)
    blink = pose_track([(0, 100), (52, 100), (55, 9), (58, 100), (90, 100)])
    assert _ease(blink, 30) == 100 and abs(_ease(blink, 55) - 9) < 1e-6
    through = pose_track([(0, 0), (10, 5), (20, 10), (90, 0)])
    assert abs(_ease(through, 11) - _ease(through, 9)) > 0.5     # no stall
    keys = [{"t": t, "s": [x, y]} for t, x, y in ((0, 0, 5), (30, 9, 5), (90, 0, 5))]
    prop = _compact({"a": 1, "k": keys})                  # one axis moves: few keys
    assert [k["t"] for k in prop["k"]] == [0, 30, LAST] and prop["k"][1]["s"] == [9, 5]
    keys[1]["s"], keys[2]["s"] = [9, 7], [0, 9]           # axes ease apart: every frame
    assert len(_compact({"a": 1, "k": keys})["k"]) == FRAMES
    print("ok")


def main():
    ap = argparse.ArgumentParser(description="Build AniCraft documents.")
    ap.add_argument("names", nargs="*")
    ap.add_argument("--force", action="store_true",
                    help="replace existing files, discarding edits made in AniCraft")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.check:
        return check()
    if args.force and not args.names:
        ap.error("--force needs the names of the critters to rebuild")
    unknown = set(args.names) - set(critters.names())
    if unknown:
        ap.error("no such critter: " + ", ".join(sorted(unknown)))
    os.makedirs(OUT_DIR, exist_ok=True)
    app = AniCraft(OUT_DIR)
    failed = []
    try:
        for name in args.names or critters.names():
            out = os.path.join(OUT_DIR, name + ".anicraft")
            if os.path.exists(out) and not args.force:
                print("kept  %s (exists; --force rebuilds it)" % name)
                continue
            try:
                Builder(app).critter(name, build(name))
                app.run("file.save", path=out, confirm=args.force)
                print("wrote %-16s %4d kB" % (name, os.path.getsize(out) // 1024))
            except RuntimeError as e:
                failed.append(name)
                print("FAILED %s: %s" % (name, e))
    finally:
        app.close()
    if failed:
        sys.exit("failed: " + ", ".join(failed))


if __name__ == "__main__":
    main()
