import math
import os
import wave
import numpy as np

SR = 44100
DUR = 6.50
N = int(SR * DUR)


def adsr(length, a=0.02, d=0.15, s=0.45, r=0.25):
    env = np.ones(length, dtype=np.float64) * s
    a_n = max(1, int(a * SR))
    d_n = max(1, int(d * SR))
    r_n = max(1, int(r * SR))
    if a_n < length:
        env[:a_n] = np.linspace(0.0, 1.0, a_n)
    d_end = min(length, a_n + d_n)
    if d_end > a_n:
        env[a_n:d_end] = np.linspace(1.0, s, d_end - a_n)
    r_start = max(0, length - r_n)
    env[r_start:] *= np.linspace(1.0, 0.0, length - r_start)
    return env


def add_stereo(buf, start_s, sig_mono, gain=1.0, pan=0.0):
    i0 = int(start_s * SR)
    if i0 >= N or i0 < 0:
        return
    i1 = min(N, i0 + len(sig_mono))
    seg = sig_mono[: i1 - i0] * gain
    l_g = math.cos((pan + 1.0) * math.pi / 4.0)
    r_g = math.sin((pan + 1.0) * math.pi / 4.0)
    buf[0, i0:i1] += seg * l_g
    buf[1, i0:i1] += seg * r_g


def felt_piano(freq, dur_s=1.2, amp=0.18):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    # Warm damped felt hammer piano tone (minimal high harmonics)
    sig = (
        np.sin(2 * math.pi * freq * t) * np.exp(-t * 1.9)
        + 0.22 * np.sin(2 * math.pi * freq * 2.0 * t) * np.exp(-t * 4.2)
        + 0.05 * np.sin(2 * math.pi * freq * 3.0 * t) * np.exp(-t * 9.0)
    )
    return sig * adsr(n, a=0.014, d=0.25, s=0.45, r=0.25) * amp


def celestial_pad(freq, dur_s=2.2, amp=0.10):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    # Subtle detuned slow chorus shimmer
    s1 = np.sin(2 * math.pi * freq * t)
    s2 = np.sin(2 * math.pi * (freq * 1.0035) * t)
    s3 = 0.25 * np.sin(2 * math.pi * (freq * 2.0) * t)
    return (0.5 * s1 + 0.5 * s2 + s3) * adsr(n, a=0.32, d=0.40, s=0.65, r=0.45) * amp


def harp_plucked(freq, dur_s=0.65, amp=0.16):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    sig = (
        np.sin(2 * math.pi * freq * t) * np.exp(-t * 5.2)
        + 0.30 * np.sin(2 * math.pi * freq * 2.0 * t) * np.exp(-t * 9.5)
    )
    return sig * np.minimum(1.0, t / 0.006) * amp


def water_drop(amp=0.24):
    n = int(0.11 * SR)
    t = np.arange(n) / SR
    # Rising pitch bubble drop (calming water droplet)
    f = 460.0 + 520.0 * (1.0 - np.exp(-t * 42.0))
    return np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t * 28.0) * np.minimum(1.0, t / 0.004) * amp


def soft_breath_swell(dur_s=1.1, amp=0.16, inhale=True):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(505 if inhale else 606)
    noise = rng.standard_normal(n)
    # Warm pink-like double box filter for silky wind/breath texture
    k = np.ones(42) / 42.0
    warm = np.convolve(np.convolve(noise, k, mode="same"), k, mode="same")
    u = t / dur_s
    env = (np.sin(math.pi * u) ** 1.8)
    f = (220 + 260 * u) if inhale else (420 - 180 * u)
    sine = 0.30 * np.sin(2 * math.pi * np.cumsum(f) / SR)
    return (warm * 1.4 + sine) * env * amp


def soft_lofi_thump(amp=0.24):
    n = int(0.20 * SR)
    t = np.arange(n) / SR
    f = 46.0 + 52.0 * np.exp(-t * 28.0)
    return np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t * 12.0) * np.minimum(1.0, t / 0.005) * amp


def build_audio(out_wav):
    buf = np.zeros((2, N), dtype=np.float64)

    # Serene ambient C Major / A Minor7 / Fmaj9 / G6 progression (~80 BPM dreamy pace)
    # 0.00 - 1.90: Cmaj9 (C4, E4, G4, B4, D5)
    # 1.90 - 3.60: Fmaj9 (F3, C4, E4, G4, A4)
    # 3.60 - 5.40: Am11 Twilight Breathwork (A3, E4, G4, B4, D5)
    # 5.40 - 6.50: G6add9 -> Cmaj9 Sunrise Lockup
    pads = [
        (0.00, 2.15, [261.63, 329.63, 392.00, 493.88], 130.81),
        (1.75, 2.05, [220.00, 261.63, 329.63, 440.00], 174.61),
        (3.45, 2.10, [220.00, 329.63, 392.00, 493.88], 110.00),
        (5.25, 1.25, [196.00, 293.66, 392.00, 493.88], 98.00),
    ]
    for st, d, notes, bass in pads:
        add_stereo(buf, st, celestial_pad(bass, d, amp=0.14), pan=0.0)
        for idx, f in enumerate(notes):
            add_stereo(buf, st + idx * 0.04, celestial_pad(f, d, amp=0.075), pan=-0.45 + idx * 0.30)

    # Felt Piano dreamy broken chords
    piano_notes = [
        (0.18, 523.25, -0.25), (0.55, 659.25, 0.15), (0.95, 587.33, -0.10),
        (1.60, 440.00, 0.20),  (2.40, 523.25, -0.20), (2.95, 659.25, 0.25),
        (3.75, 440.00, -0.15), (4.30, 587.33, 0.10),  (4.90, 659.25, -0.10),
        (5.55, 783.99, 0.0),   (5.85, 523.25, 0.15),
    ]
    for st, f, pan in piano_notes:
        add_stereo(buf, st, felt_piano(f, 1.15, amp=0.17), pan=pan)

    # Very subtle warm heartbeat / lo-fi pulse (beats softly every 0.75s)
    for bt in [0.75, 1.50, 2.25, 3.00, 3.75, 4.50, 5.25]:
        add_stereo(buf, bt, soft_lofi_thump(0.22), pan=0.0)

    # Synced QalbuCare SFX:
    # 1. Soft breeze in + serene hero bloom (0.04s)
    add_stereo(buf, 0.04, soft_breath_swell(0.65, amp=0.16, inhale=True), pan=-0.15)
    add_stereo(buf, 0.28, harp_plucked(1046.50, 0.75, amp=0.14), pan=0.20)

    # 2. 3 UI Glass Cards fan open (1.42s)
    add_stereo(buf, 1.40, soft_breath_swell(0.55, amp=0.17, inhale=True), pan=0.0)
    for idx, f in enumerate([523.25, 659.25, 783.99]):
        add_stereo(buf, 1.50 + idx * 0.10, harp_plucked(f, 0.45, amp=0.13), pan=-0.35 + idx * 0.35)

    # 3. Mood pill tap: "Takut Gagal" water-droplet click (2.05s) + Ayat harp arpeggio (2.18s)
    add_stereo(buf, 2.04, water_drop(0.26), pan=-0.35)
    for idx, f in enumerate([523.25, 659.25, 783.99, 987.77]):
        add_stereo(buf, 2.16 + idx * 0.075, harp_plucked(f, 0.55, amp=0.14), pan=-0.2 + idx * 0.16)

    # 4. Emergency Calm Mode "TARIK NAPAS" Twilight Swell (3.58s - 4.75s)
    add_stereo(buf, 3.56, soft_breath_swell(1.20, amp=0.22, inhale=True), pan=0.0)
    add_stereo(buf, 4.30, harp_plucked(1174.66, 0.90, amp=0.16), pan=-0.15)
    add_stereo(buf, 4.42, harp_plucked(1567.98, 0.85, amp=0.12), pan=0.20)

    # 5. Sunrise return & serene Lockup chime (5.38s) + soft exhale tail
    add_stereo(buf, 5.38, soft_breath_swell(0.65, amp=0.16, inhale=False), pan=0.0)
    add_stereo(buf, 5.65, harp_plucked(1046.50, 0.70, amp=0.15), pan=0.0)

    # Edge fades & soft limiting
    fade_in = int(0.02 * SR)
    fade_out = int(0.16 * SR)
    buf[:, :fade_in] *= np.linspace(0.0, 1.0, fade_in)
    buf[:, -fade_out:] *= np.linspace(1.0, 0.0, fade_out)

    peak = np.max(np.abs(buf))
    if peak > 0:
        buf = np.tanh(buf / peak * 1.25)
        buf = buf / np.max(np.abs(buf)) * (10 ** (-1.5 / 20.0))

    pcm = np.clip(buf.T * 32767.0, -32768, 32767).astype(np.int16)
    os.makedirs(os.path.dirname(out_wav), exist_ok=True)
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"Wrote {out_wav} ({DUR:.2f}s, {os.path.getsize(out_wav)} bytes)")


if __name__ == "__main__":
    build_audio(r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9\qalbucare_audio.wav")
