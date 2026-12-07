import math
import os
import wave
import numpy as np

SR = 44100
DUR = 6.50
N = int(SR * DUR)


def adsr(length, a=0.008, d=0.10, s=0.38, r=0.16):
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


def warm_rhodes(freq, dur_s, amp=0.11):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    sig = (
        np.sin(2 * math.pi * freq * t)
        + 0.24 * np.sin(2 * math.pi * freq * 2.0 * t) * np.exp(-t * 3.0)
        + 0.08 * np.sin(2 * math.pi * freq * 4.0 * t) * np.exp(-t * 14.0)
    )
    return sig * adsr(n, a=0.012, d=0.22, s=0.52, r=0.20) * amp


def crystal_bell(freq, dur_s=0.45, amp=0.18):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    sig = (
        np.sin(2 * math.pi * freq * t) * np.exp(-t * 7.0)
        + 0.32 * np.sin(2 * math.pi * freq * 2.0 * t) * np.exp(-t * 14.0)
        + 0.14 * np.sin(2 * math.pi * freq * 3.0 * t) * np.exp(-t * 22.0)
    )
    return sig * np.minimum(1.0, t / 0.0025) * amp


def notif_chime(base_f=987.77, amp=0.18):
    n = int(0.32 * SR)
    c1 = crystal_bell(base_f, 0.25, amp)
    c2 = crystal_bell(base_f * 1.25, 0.30, amp * 0.9)
    out = np.zeros(n + int(0.08 * SR), dtype=np.float64)
    out[:len(c1)] += c1
    off = int(0.065 * SR)
    out[off:off + len(c2)] += c2
    return out


def tasbih_tap(freq=740.0, amp=0.22):
    # Subtle wooden/glass tasbih bead click + soft pitch sparkle
    n = int(0.14 * SR)
    t = np.arange(n) / SR
    click = np.sin(2 * math.pi * (880 + 700 * np.exp(-t * 90)) * t) * np.exp(-t * 85.0) * 0.24
    tone = np.sin(2 * math.pi * freq * t) * np.exp(-t * 14.0) * 0.18
    return (click + tone) * np.minimum(1.0, t / 0.002) * amp


def soft_kick(amp=0.30):
    n = int(0.18 * SR)
    t = np.arange(n) / SR
    f = 46.0 + 75.0 * np.exp(-t * 32.0)
    return np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t * 14.0) * np.minimum(1.0, t / 0.003) * amp


def shaker(amp=0.08):
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(808)
    noise = rng.standard_normal(n)
    hp = np.diff(np.diff(noise, prepend=0.0), prepend=0.0)
    return hp * np.exp(-t * 50.0) * amp * 0.30


def dawn_whoosh(dur_s=0.40, amp=0.17, upward=True):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(811 if upward else 812)
    noise = rng.standard_normal(n)
    sm = np.convolve(noise, np.ones(22) / 22.0, mode="same")
    hp = noise * 0.35 - sm * 0.22
    u = t / dur_s
    env = np.sin(math.pi * u) ** 1.6
    f = (260 + 480 * u) if upward else (620 - 380 * u)
    return (hp + 0.25 * np.sin(2 * math.pi * np.cumsum(f) / SR)) * env * amp


def build_audio(out_wav):
    buf = np.zeros((2, N), dtype=np.float64)

    # Warm uplifting D Major9 progression (110 BPM, calm clarity)
    chords = [
        (0.00, 1.80, [293.66, 369.99, 440.00, 554.37], 146.83),  # Dmaj9
        (1.75, 2.35, [246.94, 293.66, 369.99, 493.88], 123.47),  # Bm7/9
        (4.05, 1.45, [196.00, 293.66, 369.99, 493.88], 98.00),   # Gmaj7
        (5.45, 1.05, [220.00, 329.63, 440.00, 554.37], 110.00),  # A6
    ]
    for st, d, notes, bass in chords:
        add_stereo(buf, st, warm_rhodes(bass, d, amp=0.15), pan=0.0)
        for idx, f in enumerate(notes):
            add_stereo(buf, st + idx * 0.02, warm_rhodes(f, d, amp=0.095), pan=-0.38 + idx * 0.25)

    # Gentle steady heartbeat pulse (every 0.545s)
    tb = 0.0
    st_i = 0
    while tb < DUR - 0.18:
        add_stereo(buf, tb, soft_kick(0.28), pan=0.0)
        if st_i % 2 == 1:
            add_stereo(buf, tb + 0.27, shaker(0.11), pan=0.25)
        tb += 0.545
        st_i += 1

    # Synced DZIKR Lock-Screen SFX:
    # 1. Dawn shimmer in (0.04s)
    add_stereo(buf, 0.04, dawn_whoosh(0.40, 0.18, True), pan=-0.15)
    add_stereo(buf, 0.18, crystal_bell(1174.66, 0.45, 0.16), pan=0.2)

    # 2. Three gentle Lock-Screen Notification Chimes (0.48s, 0.78s, 1.08s)
    for idx, f in enumerate([739.99, 880.00, 987.77]):
        add_stereo(buf, 0.48 + idx * 0.30, notif_chime(f, 0.14), pan=-0.2 + idx * 0.2)

    # 3. 3D Isometric Transition Swoosh (1.68s)
    add_stereo(buf, 1.66, dawn_whoosh(0.36, 0.18, True), pan=0.0)

    # 4. Three Tasbih Widget Counter Taps: 1/33 -> 2/33 -> 3/33 (2.30s, 2.72s, 3.14s!)
    for idx, f in enumerate([739.99, 880.00, 1174.66]):
        add_stereo(buf, 2.30 + idx * 0.42, tasbih_tap(f, 0.36), pan=-0.15)
        add_stereo(buf, 2.32 + idx * 0.42, crystal_bell(f * 1.5, 0.25, 0.10), pan=0.15)

    # 5. Flatten into Day-Cycle Trio Swoosh (4.06s) + 3 Cycle Chimes (4.28, 4.46, 4.64s)
    add_stereo(buf, 4.04, dawn_whoosh(0.36, 0.18, True), pan=0.1)
    for idx, f in enumerate([587.33, 739.99, 880.00]):
        add_stereo(buf, 4.28 + idx * 0.18, crystal_bell(f, 0.34, 0.16), pan=-0.35 + idx * 0.35)

    # 6. Golden Closing Lockup Bell (5.58s) + Outro Swoosh
    add_stereo(buf, 5.56, crystal_bell(1174.66, 0.65, 0.22), pan=0.0)
    add_stereo(buf, 6.08, dawn_whoosh(0.38, 0.17, False), pan=0.2)

    fade_in = int(0.015 * SR)
    fade_out = int(0.14 * SR)
    buf[:, :fade_in] *= np.linspace(0.0, 1.0, fade_in)
    buf[:, -fade_out:] *= np.linspace(1.0, 0.0, fade_out)

    peak = np.max(np.abs(buf))
    if peak > 0:
        buf = np.tanh(buf / peak * 1.30)
        buf = buf / np.max(np.abs(buf)) * (10 ** (-1.3 / 20.0))

    pcm = np.clip(buf.T * 32767.0, -32768, 32767).astype(np.int16)
    os.makedirs(os.path.dirname(out_wav), exist_ok=True)
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"Wrote {out_wav} ({DUR:.2f}s, {os.path.getsize(out_wav)} bytes)")


if __name__ == "__main__":
    build_audio(r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9\dzikr_audio.wav")
