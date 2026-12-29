"""Synthesize Pebble's sound effects, one per action. No samples, so no licences.

Usage: python tools/gen_pebble_sounds.py [out_dir]   (default: app/src/main/assets/sounds/pebble)
Writes <action>.wav, then encodes <action>.ogg with ffmpeg ($FFMPEG, else PATH)
(Android's MediaPlayer plays either; Ogg is ~10x smaller).

The penguin voice is a buzzy pulse wave pushed through two vocal formants, with a
pitch wobble: the honky, nasal "gak" that cartoon penguins make.
"""
import os, shutil, subprocess, sys, wave
import numpy as np

SR = 22050
rng = np.random.default_rng(7)  # fixed seed: the same sounds on every run


def t_axis(dur):
    return np.arange(int(SR * dur)) / SR


def env(n, attack=0.01, release=0.08):
    """Linear attack, exponential-ish release, as a gain curve of n samples."""
    e = np.ones(n)
    a, r = int(SR * attack), int(SR * release)
    if a:
        e[:a] = np.linspace(0, 1, a)
    if r:
        e[-r:] *= np.linspace(1, 0, r) ** 2
    return e


def resonator(x, freq, q):
    """Two-pole band-pass filter: the formants of the beak."""
    w = 2 * np.pi * freq / SR
    r = np.exp(-w / (2 * q))
    a1, a2 = -2 * r * np.cos(w), r * r
    y = np.zeros_like(x)
    y1 = y2 = 0.0
    g = 1 - r
    for i, v in enumerate(x):
        y0 = g * v - a1 * y1 - a2 * y2
        y[i] = y0
        y2, y1 = y1, y0
    return y


def lowpass(x, cutoff):
    a = np.exp(-2 * np.pi * cutoff / SR)
    y = np.zeros_like(x)
    prev = 0.0
    for i, v in enumerate(x):
        prev = (1 - a) * v + a * prev
        y[i] = prev
    return y


def honk(dur, f0, f1=None, formants=(900, 1600), wobble=6.0, buzz=0.35):
    """One penguin call: pitch glides f0 -> f1 with vibrato, through the formants."""
    t = t_axis(dur)
    f1 = f0 if f1 is None else f1
    freq = np.linspace(f0, f1, len(t)) * (1 + 0.04 * np.sin(2 * np.pi * wobble * t))
    phase = np.cumsum(freq) / SR
    pulse = np.where((phase % 1.0) < buzz, 1.0, -1.0)  # narrow pulse = nasal, reedy
    pulse += 0.15 * rng.standard_normal(len(t))        # breath
    v = resonator(pulse, formants[0], 6) + 0.7 * resonator(pulse, formants[1], 8)
    return v * env(len(t), 0.012, min(0.1, dur / 3))


def tone(dur, f0, f1=None, shape="sine"):
    t = t_axis(dur)
    f1 = f0 if f1 is None else f1
    freq = np.geomspace(f0, f1, len(t))
    phase = 2 * np.pi * np.cumsum(freq) / SR
    return np.sin(phase) if shape == "sine" else np.sign(np.sin(phase)) * 0.5


def noise_burst(dur, cutoff, attack=0.002, release=None):
    n = int(SR * dur)
    return lowpass(rng.standard_normal(n), cutoff) * env(n, attack, release or dur * 0.8)


def thump(dur=0.09, f=110):
    """A soft webbed foot on snow: a low sine drop plus a puff of filtered noise."""
    body = tone(dur, f * 1.6, f) * env(int(SR * dur), 0.002, dur * 0.9)
    return body * 0.9 + noise_burst(dur, 900) * 0.6


def place(track, clip, at, gain=1.0):
    i = int(SR * at)
    end = min(len(track), i + len(clip))
    track[i:end] += clip[: end - i] * gain


def silence(dur):
    return np.zeros(int(SR * dur))


# ------------------------------------------------------------------ effects
def walk():
    s = silence(1.6)
    for k in range(4):
        place(s, thump(0.1, 105 + 10 * (k % 2)), 0.05 + k * 0.32)
    place(s, honk(0.16, 520, 600, (1000, 1800)), 1.35, 0.55)  # a contented little "gak"
    return s


def run():
    s = silence(1.3)
    for k in range(9):
        place(s, thump(0.06, 140 + 15 * (k % 2)), 0.03 + k * 0.11, 0.85)
    whoosh = noise_burst(0.7, 2500, 0.25, 0.4) * np.linspace(0.2, 1, int(SR * 0.7))
    place(s, whoosh, 0.35, 0.45)
    return s


def talk():
    s = silence(1.5)
    at = 0.0
    for f0, f1, d in [(430, 520, 0.12), (520, 450, 0.1), (470, 600, 0.14), (560, 480, 0.11), (600, 700, 0.18)]:
        place(s, honk(d, f0, f1, (950, 1700)), at, 0.9)
        at += d + 0.06
    return s


def shout():
    s = silence(1.6)
    place(s, honk(0.18, 380, 520, (800, 1500), buzz=0.3), 0.0, 0.8)           # wind-up
    place(s, honk(0.9, 520, 780, (850, 1550), wobble=9, buzz=0.28), 0.22, 1.2)  # the big bray
    place(s, honk(0.35, 760, 520, (850, 1550), wobble=9, buzz=0.28), 1.1, 0.9)  # trailing off
    return s


def jump():
    s = silence(1.4)
    boing = tone(0.45, 180, 900) * env(int(SR * 0.45), 0.005, 0.15)
    boing *= 1 + 0.35 * np.sin(2 * np.pi * 22 * t_axis(0.45))  # the spring's wobble
    place(s, boing, 0.08, 0.7)
    place(s, honk(0.14, 650, 820, (1100, 1900)), 0.4, 0.5)  # "whee"
    place(s, thump(0.14, 85), 0.95, 1.1)                      # landing
    return s


def eat():
    s = silence(1.8)
    for k in range(3):
        chomp = noise_burst(0.07, 3000, 0.001, 0.05) + 0.6 * tone(0.07, 260, 160) * env(int(SR * 0.07), 0.001, 0.06)
        place(s, chomp, 0.1 + k * 0.3, 0.8)
    gulp = tone(0.22, 420, 140) * env(int(SR * 0.22), 0.01, 0.1)
    place(s, gulp, 1.0, 0.8)
    place(s, honk(0.22, 600, 760, (1000, 1800)), 1.35, 0.6)  # happy chirp
    return s


def drink():
    s = silence(1.8)
    for k in range(3):
        at = 0.1 + k * 0.32
        place(s, tone(0.12, 300, 650) * env(int(SR * 0.12), 0.005, 0.06), at, 0.6)  # glug rising
        for b in range(3):                                                         # bubbles
            f = 700 + 300 * rng.random()
            place(s, tone(0.04, f, f * 1.6) * env(int(SR * 0.04), 0.002, 0.03), at + 0.13 + b * 0.04, 0.3)
    ahh = honk(0.5, 330, 280, (750, 1200), wobble=4, buzz=0.45) * 0.7  # a soft, satisfied "ahh"
    place(s, ahh, 1.15, 0.8)
    return s


EFFECTS = dict(walk=walk, run=run, talk=talk, shout=shout, jump=jump, eat=eat, drink=drink)


def write_wav(path, x):
    peak = np.max(np.abs(x)) or 1.0
    x = np.clip(x / peak * 0.89, -1, 1)  # normalise to -1 dB so every effect is equally loud
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "app", "src", "main", "assets", "sounds", "pebble")
    os.makedirs(out, exist_ok=True)
    ffmpeg = os.environ.get("FFMPEG") or shutil.which("ffmpeg")  # FFMPEG overrides a broken PATH entry
    for name, make in EFFECTS.items():
        x = make()
        assert np.isfinite(x).all() and np.max(np.abs(x)) > 0, f"{name}: empty or broken signal"
        wav = os.path.join(out, f"{name}.wav")
        write_wav(wav, x)
        if ffmpeg:
            ogg = wav[:-4] + ".ogg"
            subprocess.run([ffmpeg, "-y", "-loglevel", "error", "-i", wav, "-c:a", "libvorbis", "-q:a", "4", ogg], check=True)
            os.remove(wav)  # the app needs only the Ogg
            print(f"{name:6} {len(x) / SR:.2f} s -> {os.path.basename(ogg)} ({os.path.getsize(ogg) // 1024} KB)")
        else:
            print(f"{name:6} {len(x) / SR:.2f} s -> {os.path.basename(wav)} (no ffmpeg: kept as WAV)")


if __name__ == "__main__":
    main()
