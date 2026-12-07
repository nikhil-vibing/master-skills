#!/usr/bin/env python3
"""Render UI earcons (short app sounds) from a JSON spec to mono WAV files.

Usage:  python3 earcon_gen.py spec.json OUT_DIR
Needs:  numpy (pip install numpy --break-system-packages if missing)

Spec format:
{
  "sample_rate": 48000,
  "key_root_midi": 72,              # optional, for reference only
  "sounds": [
    {"id": "vc_join", "tier": "primary", "voice": "marimba",
     "notes": [[72, 0, 140], [79, 90, 220]]},   # [midi, start_ms, dur_ms]
    ...
  ]
}
voice: sine | soft_bell | marimba | pluck | fm_glass | click
tier:  hero | primary | secondary   (sets peak level)
Optional per sound: "attack_ms" (default 4), "brightness" 0..1 (default 0.5),
"glide_semitones" (pitch slide over each note, e.g. 2 or -2), "tail_ms" (default 80).
"""
import json, os, sys, wave
import numpy as np

TIER_PEAK_DBFS = {"hero": -3.0, "primary": -6.0, "secondary": -10.0}


def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


def render_note(voice, f0, dur_s, sr, attack_ms, brightness, glide):
    n = int(dur_s * sr)
    t = np.arange(n) / sr
    # optional pitch glide (in semitones over the note)
    f = f0 * 2 ** ((glide * t / max(dur_s, 1e-6)) / 12.0)
    phase = 2 * np.pi * np.cumsum(f) / sr
    b = brightness
    if voice == "sine":
        sig = np.sin(phase)
        decay = 6.0 / dur_s
    elif voice == "soft_bell":  # slightly inharmonic partials, long-ish decay
        parts = [(1.0, 1.0), (2.76, 0.35 * b), (5.40, 0.15 * b), (2.0, 0.2)]
        sig = sum(a * np.sin(phase * r) * np.exp(-t * (3 + 4 * r) / dur_s) for r, a in parts)
        decay = 3.0 / dur_s
    elif voice == "marimba":  # strong fundamental + 4th partial that dies fast
        sig = np.sin(phase) + 0.4 * b * np.sin(phase * 4.0) * np.exp(-t * 60) \
            + 0.15 * np.sin(phase * 10.0) * np.exp(-t * 150)
        decay = 7.0 / dur_s
    elif voice == "pluck":
        sig = sum((0.6 ** k) * np.sin(phase * (k + 1)) * np.exp(-t * (8 + 10 * k * (1.2 - b)))
                  for k in range(6))
        decay = 5.0 / dur_s
    elif voice == "fm_glass":  # FM: carrier with decaying modulation index
        index = (1.0 + 3.0 * b) * np.exp(-t * 18)
        sig = np.sin(phase + index * np.sin(phase * 3.5))
        decay = 4.0 / dur_s
    elif voice == "click":  # filtered noise burst + tiny tone, for transients
        rng = np.random.default_rng(1)
        noise = rng.standard_normal(n)
        k = max(1, int(sr / (2000 + 6000 * b)))
        noise = np.convolve(noise, np.ones(k) / k, mode="same")
        sig = 0.7 * noise * np.exp(-t * 120) + 0.3 * np.sin(phase) * np.exp(-t * 60)
        decay = 0.0
    else:
        raise ValueError(f"unknown voice {voice}")
    env = np.exp(-t * decay)
    a = max(1, int(attack_ms / 1000 * sr))
    env[:a] *= np.linspace(0, 1, a)
    return sig * env


def render_sound(s, sr):
    tail = s.get("tail_ms", 80) / 1000
    end = max(st + du for _, st, du in s["notes"]) / 1000 + tail
    out = np.zeros(int(end * sr) + 1)
    for midi, st, du in s["notes"]:
        note = render_note(s.get("voice", "sine"), mtof(midi), (du / 1000) + tail, sr,
                           s.get("attack_ms", 4), s.get("brightness", 0.5),
                           s.get("glide_semitones", 0))
        i = int(st / 1000 * sr)
        out[i:i + len(note)] += note[: len(out) - i]
    # de-click fade out, DC removal, peak-normalise to tier level
    fo = min(len(out), int(0.01 * sr))
    out[-fo:] *= np.linspace(1, 0, fo)
    out -= out.mean()
    peak = np.max(np.abs(out)) or 1.0
    out = out / peak * 10 ** (TIER_PEAK_DBFS.get(s.get("tier", "primary"), -6) / 20)
    return out


def write_wav(path, x, sr):
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())


def main():
    spec = json.load(open(sys.argv[1]))
    out_dir = sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    sr = spec.get("sample_rate", 48000)
    for s in spec["sounds"]:
        x = render_sound(s, sr)
        p = os.path.join(out_dir, f"{s['id']}.wav")
        write_wav(p, x, sr)
        print(f"{p}  {len(x) / sr * 1000:.0f} ms  tier={s.get('tier', 'primary')}")


if __name__ == "__main__":
    main()
