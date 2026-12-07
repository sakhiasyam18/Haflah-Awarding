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


def synth_pad(freq, dur_s, amp=0.11):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    sig = (
        np.sin(2 * math.pi * freq * t)
        + 0.28 * np.sin(2 * math.pi * freq * 2.0 * t) * np.exp(-t * 2.4)
        + 0.10 * np.sin(2 * math.pi * freq * 3.0 * t) * np.exp(-t * 5.0)
    )
    return sig * adsr(n, a=0.012, d=0.18, s=0.55, r=0.15) * amp


def crisp_pluck(freq, dur_s=0.28, amp=0.20):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    sig = (
        np.sin(2 * math.pi * freq * t) * np.exp(-t * 11.5)
        + 0.30 * np.sin(2 * math.pi * freq * 2.0 * t) * np.exp(-t * 22.0)
        + 0.14 * np.sin(2 * math.pi * freq * 3.0 * t) * np.exp(-t * 36.0)
    )
    return sig * np.minimum(1.0, t / 0.002) * amp


def punch_kick(amp=0.42):
    n = int(0.17 * SR)
    t = np.arange(n) / SR
    f = 48.0 + 115.0 * np.exp(-t * 42.0)
    return np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t * 15.0) * np.minimum(1.0, t / 0.0018) * amp


def hihat(bright=True, amp=0.11):
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(91 if bright else 92)
    noise = rng.standard_normal(n)
    hp = np.diff(np.diff(noise, prepend=0.0), prepend=0.0)
    return hp * np.exp(-t * (65.0 if bright else 34.0)) * amp * 0.34


def lock_slam():
    # Crisp metallic lock clack + tactile sub punch
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    sub = np.sin(2 * math.pi * (42 + 120 * np.exp(-t * 55)) * t) * np.exp(-t * 16.0) * 0.50
    clack = (np.sin(2 * math.pi * 1850 * t) + 0.6 * np.sin(2 * math.pi * 3100 * t)) * np.exp(-t * 95.0) * 0.34
    clack2 = np.sin(2 * math.pi * 2400 * np.maximum(0, t - 0.028)) * np.exp(-np.maximum(0, t - 0.028) * 110.0) * (t >= 0.028) * 0.28
    return (sub + clack + clack2) * np.minimum(1.0, t / 0.001)


def unlock_pop():
    # Crisp bright spring release click (opposite of lock)
    n = int(0.10 * SR)
    t = np.arange(n) / SR
    f = 750.0 + 1650.0 * (1.0 - np.exp(-t * 65.0))
    return np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t * 42.0) * 0.34


def ai_pulse(dur_s=0.75, amp=0.15):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    u = t / dur_s
    env = np.sin(math.pi * u) ** 1.3
    mod = 0.6 + 0.4 * np.sin(2 * math.pi * 6.0 * t)
    sig = np.sin(2 * math.pi * 554.37 * t) + 0.35 * np.sin(2 * math.pi * 830.61 * t)
    return sig * mod * env * amp


def whoosh(dur_s=0.35, amp=0.20, upward=True):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(707 if upward else 708)
    noise = rng.standard_normal(n)
    sm = np.convolve(noise, np.ones(16) / 16.0, mode="same")
    hp = noise * 0.45 - sm * 0.35
    u = t / dur_s
    env = np.sin(math.pi * u) ** 1.5
    f = (280 + 680 * u) if upward else (760 - 460 * u)
    return (hp + 0.25 * np.sin(2 * math.pi * np.cumsum(f) / SR)) * env * amp


def build_audio(out_wav):
    buf = np.zeros((2, N), dtype=np.float64)

    # Fresh bright A Major / F#m9 / Dmaj9 / E6 energetic groove (~124 BPM, beat ~ 0.484s)
    chords = [
        (0.00, 1.70, [185.00, 277.18, 329.63, 415.30], 92.50),   # F#m9 (tense focus)
        (1.68, 1.80, [293.66, 369.99, 440.00, 554.37], 146.83),  # Dmaj9 (rising AI analysis)
        (3.44, 1.55, [220.00, 277.18, 329.63, 493.88], 110.00),  # Amaj9 (bright UNLOCK!)
        (4.95, 1.55, [246.94, 329.63, 415.30, 554.37], 123.47),  # E13sus4 -> E
    ]
    for st, d, notes, bass in chords:
        add_stereo(buf, st, synth_pad(bass, d, amp=0.16), pan=-0.05)
        for idx, f in enumerate(notes):
            add_stereo(buf, st + idx * 0.015, synth_pad(f, d, amp=0.09), pan=-0.38 + idx * 0.25)

    # Punchy groove beats + hi-hats (clean pulse across 0..6.3s)
    beat = 0.484
    tb = 0.0
    st_i = 0
    while tb < DUR - 0.18:
        add_stereo(buf, tb, punch_kick(0.38), pan=0.0)
        if st_i % 2 == 1:
            add_stereo(buf, tb, crisp_pluck(440.0, 0.11, 0.08), pan=0.25)
        add_stereo(buf, tb + beat * 0.5, hihat(True, 0.13), pan=0.30)
        if tb + beat * 0.25 < DUR - 0.2:
            add_stereo(buf, tb + beat * 0.25, hihat(False, 0.06), pan=-0.25)
        tb += beat
        st_i += 1

    # Synced SFX Choreography:
    # 1. Intro breeze & slide-in
    add_stereo(buf, 0.03, whoosh(0.32, 0.20, True), pan=-0.2)
    add_stereo(buf, 0.18, crisp_pluck(659.25, 0.22, 0.18), pan=0.2)

    # 2. LOCK SLAM at t = 0.68s ("Instagram Terkunci 🔒")
    add_stereo(buf, 0.68, lock_slam(), pan=-0.15)
    add_stereo(buf, 0.72, crisp_pluck(554.37, 0.24, 0.18), pan=0.25)

    # 3. Phone glides to CENTER + flanking Whisper/Checker cards (1.65s - 2.15s)
    add_stereo(buf, 1.62, whoosh(0.34, 0.22, True), pan=0.0)
    add_stereo(buf, 1.92, crisp_pluck(659.25, 0.20, 0.18), pan=-0.45)
    add_stereo(buf, 2.10, crisp_pluck(739.99, 0.20, 0.18), pan=0.45)

    # 4. Whisper Voice AI listening shimmer (1.95s - 2.80s) + Check AI ping (2.82s)
    add_stereo(buf, 1.98, ai_pulse(0.82, amp=0.14), pan=0.0)
    add_stereo(buf, 2.82, crisp_pluck(987.77, 0.26, 0.22), pan=0.0)
    add_stereo(buf, 2.94, crisp_pluck(1108.73, 0.24, 0.18), pan=0.3)

    # 5. RECITE-TO-UNLOCK BRIGHT CHIME + SPRING UNLOCK (3.44s! 🔓✨)
    add_stereo(buf, 3.44, unlock_pop(), pan=0.0)
    for idx, f in enumerate([659.25, 880.00, 1108.73, 1318.51]):
        add_stereo(buf, 3.46 + idx * 0.055, crisp_pluck(f, 0.36, 0.19), pan=-0.3 + idx * 0.2)

    # 6. Swoosh to Kinetic Split-Bento Grid (4.02s) + 5 flow step ticks (4.24..4.88s)
    add_stereo(buf, 4.00, whoosh(0.34, 0.20, True), pan=-0.15)
    for k, f in enumerate([554.37, 659.25, 739.99, 880.00, 1108.73]):
        add_stereo(buf, 4.24 + k * 0.15, crisp_pluck(f, 0.16, 0.14), pan=-0.4 + k * 0.2)

    # 7. Closing Signature Lockup Bell (5.56s) + Outro Swoosh (6.08s)
    add_stereo(buf, 5.56, crisp_pluck(1318.51, 0.45, 0.22), pan=0.0)
    add_stereo(buf, 6.08, whoosh(0.38, 0.20, False), pan=0.2)

    # Clean fades & limit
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
    build_audio(r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9\ritun_audio.wav")
