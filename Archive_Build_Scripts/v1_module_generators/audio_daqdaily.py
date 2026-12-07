import math
import os
import wave
import numpy as np

SR = 44100
DUR = 6.50
N = int(SR * DUR)


def adsr(length, a=0.005, d=0.08, s=0.35, r=0.14):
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


def warm_pad(freq, dur_s, amp=0.12):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    sig = (
        np.sin(2 * math.pi * freq * t)
        + 0.30 * np.sin(2 * math.pi * freq * 2.0 * t) * np.exp(-t * 2.5)
        + 0.12 * np.sin(2 * math.pi * freq * 3.0 * t) * np.exp(-t * 5.5)
    )
    return sig * adsr(n, a=0.015, d=0.22, s=0.55, r=0.18) * amp


def glass_pluck(freq, dur_s=0.30, amp=0.22):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    sig = (
        np.sin(2 * math.pi * freq * t) * np.exp(-t * 10.5)
        + 0.25 * np.sin(2 * math.pi * freq * 2.0 * t) * np.exp(-t * 20.0)
        + 0.10 * np.sin(2 * math.pi * freq * 4.0 * t) * np.exp(-t * 36.0)
    )
    return sig * np.minimum(1.0, t / 0.0025) * amp


def soft_kick(dur_s=0.16, amp=0.38):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    f = 50.0 + 98.0 * np.exp(-t * 38.0)
    return np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t * 15.0) * np.minimum(1.0, t / 0.002) * amp


def crisp_tick(amp=0.10, bright=True):
    n = int(0.045 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(77 if bright else 33)
    noise = rng.standard_normal(n)
    hp = np.diff(np.diff(noise, prepend=0.0), prepend=0.0)
    return hp * np.exp(-t * (60.0 if bright else 35.0)) * amp * 0.32


def ui_key_click(pitch=1400.0, amp=0.16):
    n = int(0.032 * SR)
    t = np.arange(n) / SR
    f = pitch + 900.0 * np.exp(-t * 140.0)
    return np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t * 110.0) * amp


def qr_sweep(dur_s=0.48, amp=0.16):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    u = t / dur_s
    env = np.sin(math.pi * u) ** 1.4
    f = 580.0 + 520.0 * u
    tone = np.sin(2 * math.pi * np.cumsum(f) / SR)
    shimmer = 0.35 * np.sin(2 * math.pi * np.cumsum(f * 2.0) / SR)
    return (tone + shimmer) * env * amp


def whoosh(dur_s=0.38, amp=0.18, upward=True):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(301 if upward else 302)
    noise = rng.standard_normal(n)
    sm = np.convolve(noise, np.ones(16) / 16.0, mode="same")
    hp_mix = noise * 0.42 - sm * 0.32
    u = t / dur_s
    env = np.sin(math.pi * u) ** 1.6
    f_sw = (260 + 620 * u) if upward else (740 - 460 * u)
    tone = 0.22 * np.sin(2 * math.pi * np.cumsum(f_sw) / SR)
    return (hp_mix + tone) * env * amp


def build_audio(out_wav):
    buf = np.zeros((2, N), dtype=np.float64)

    # Fresh bright E Major groove at 120 BPM (0.5s beat):
    # 0.0-2.0: Amaj9 -> 2.0-4.0: F#m11 -> 4.0-5.5: C#m9 -> 5.5-6.5: B6sus4 -> E
    chords = [
        (0.0, 1.95, [220.00, 277.18, 329.63, 415.30], 110.00),
        (2.0, 1.95, [185.00, 277.18, 329.63, 493.88], 92.50),
        (4.0, 1.45, [277.18, 329.63, 415.30, 493.88], 138.59),
        (5.5, 1.00, [246.94, 329.63, 415.30, 554.37], 123.47),
    ]
    for st, d, notes, bass in chords:
        add_stereo(buf, st, warm_pad(bass, d, amp=0.16), pan=-0.08)
        for idx, f in enumerate(notes):
            add_stereo(buf, st + idx * 0.016, warm_pad(f, d, amp=0.095), pan=-0.35 + idx * 0.23)

    # Tight modern beat + shaker
    beat = 0.5
    t_b = 0.0
    step = 0
    while t_b < DUR - 0.15:
        add_stereo(buf, t_b, soft_kick(0.16, 0.36), pan=0.0)
        if step % 2 == 1:
            add_stereo(buf, t_b, glass_pluck(493.88, 0.12, 0.08), pan=0.28)
        add_stereo(buf, t_b + 0.25, crisp_tick(0.13, True), pan=0.32)
        if step % 2 == 0 and t_b + 0.125 < DUR - 0.2:
            add_stereo(buf, t_b + 0.125, crisp_tick(0.07, False), pan=-0.28)
        t_b += beat
        step += 1

    # Melodic tech plucks
    melody = [
        (0.25, 659.25, -0.2),  # E5
        (0.50, 830.61, 0.2),   # G#5
        (0.75, 987.77, -0.15), # B5
        (1.50, 659.25, 0.1),   # E5
        (4.50, 830.61, -0.15), # G#5
        (5.00, 987.77, 0.2),   # B5
        (5.50, 1108.73, 0.0),  # C#6
        (5.75, 1318.51, 0.1),  # E6
    ]
    for st, f, pan in melody:
        add_stereo(buf, st, glass_pluck(f, 0.32, 0.14), pan=pan)

    # Synced UI SFX Layer for DAQDaily
    # 1. Opening swoosh + hero bloom
    add_stereo(buf, 0.04, whoosh(0.40, amp=0.22, upward=True), pan=-0.2)
    add_stereo(buf, 0.28, glass_pluck(1318.51, 0.40, 0.18), pan=0.2)

    # 2. Masalah -> Keunggulan card flips (0.95, 1.15, 1.35s)
    for idx, f in enumerate([659.25, 739.99, 830.61]):
        add_stereo(buf, 0.95 + idx * 0.20, glass_pluck(f, 0.16, 0.16), pan=-0.3 + idx * 0.25)

    # 3. Swoosh to Presensi QR interactive simulation (1.68s)
    add_stereo(buf, 1.65, whoosh(0.34, amp=0.18, upward=True), pan=0.0)

    # 4. Soft reflection typing cadence (2.02 - 2.50s)
    for k in range(6):
        add_stereo(buf, 2.02 + k * 0.085, ui_key_click(1350 + k * 65, 0.14), pan=-0.12 + k * 0.04)

    # 5. Click "Generate QR" button (2.64s) + QR card pop (2.82s)
    add_stereo(buf, 2.64, ui_key_click(980.0, 0.30), pan=0.15)
    add_stereo(buf, 2.82, glass_pluck(987.77, 0.28, 0.22), pan=0.25)

    # 6. QR laser scan sweep (3.12 - 3.60s) -> Verification Chime ✓ (3.66s)
    add_stereo(buf, 3.12, qr_sweep(0.48, amp=0.18), pan=0.28)
    add_stereo(buf, 3.64, glass_pluck(987.77, 0.26, 0.20), pan=0.1)
    add_stereo(buf, 3.74, glass_pluck(1318.51, 0.42, 0.25), pan=0.25)

    # 7. Swoosh to Grafik & Fitur Unggulan (4.20s) + 4 feature pops (4.42..4.87s)
    add_stereo(buf, 4.18, whoosh(0.34, amp=0.18, upward=True), pan=-0.1)
    for idx, f in enumerate([659.25, 830.61, 987.77, 1108.73]):
        add_stereo(buf, 4.42 + idx * 0.15, glass_pluck(f, 0.20, 0.17), pan=-0.35 + idx * 0.22)

    # 8. Closing Lockup Bell (5.66s) + Outro Swoosh (6.10s)
    add_stereo(buf, 5.66, glass_pluck(1318.51, 0.45, 0.22), pan=0.0)
    add_stereo(buf, 6.08, whoosh(0.40, amp=0.20, upward=False), pan=0.2)

    # Clean edge fades & soft limit to -1.2 dBFS
    fade_in = int(0.015 * SR)
    fade_out = int(0.12 * SR)
    buf[:, :fade_in] *= np.linspace(0.0, 1.0, fade_in)
    buf[:, -fade_out:] *= np.linspace(1.0, 0.0, fade_out)
    peak = np.max(np.abs(buf))
    if peak > 0:
        buf = np.tanh(buf / peak * 1.35)
        buf = buf / np.max(np.abs(buf)) * (10 ** (-1.2 / 20.0))

    pcm = np.clip(buf.T * 32767.0, -32768, 32767).astype(np.int16)
    os.makedirs(os.path.dirname(out_wav), exist_ok=True)
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"Wrote {out_wav} ({DUR:.2f}s, {os.path.getsize(out_wav)} bytes)")


if __name__ == "__main__":
    build_audio(r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9\daqdaily_audio.wav")
