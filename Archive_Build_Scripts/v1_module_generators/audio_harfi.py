import math
import os
import wave
import numpy as np

SR = 44100
DUR = 6.50
N = int(SR * DUR)


def adsr(length, a=0.005, d=0.08, s=0.3, r=0.12):
    t = np.linspace(0, length / SR, length, endpoint=False)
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
    if i0 >= N:
        return
    i1 = min(N, i0 + len(sig_mono))
    seg = sig_mono[: i1 - i0] * gain
    l_g = math.cos((pan + 1.0) * math.pi / 4.0)
    r_g = math.sin((pan + 1.0) * math.pi / 4.0)
    buf[0, i0:i1] += seg * l_g
    buf[1, i0:i1] += seg * r_g


def rhodes_note(freq, dur_s, amp=0.25):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    # Warm bell-tine attack + mellow fundamental
    body = np.sin(2 * math.pi * freq * t) * np.exp(-t * 2.4)
    harm2 = 0.25 * np.sin(2 * math.pi * freq * 2.0 * t) * np.exp(-t * 5.0)
    tine = 0.14 * np.sin(2 * math.pi * freq * 4.0 * t) * np.exp(-t * 18.0)
    sig = (body + harm2 + tine) * adsr(n, a=0.008, d=0.18, s=0.55, r=0.16)
    return sig * amp


def marimba_pluck(freq, dur_s=0.35, amp=0.28):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    sig = (
        np.sin(2 * math.pi * freq * t) * np.exp(-t * 11.0)
        + 0.28 * np.sin(2 * math.pi * freq * 3.98 * t) * np.exp(-t * 32.0)
    )
    attack = np.minimum(1.0, t / 0.003)
    return sig * attack * amp


def soft_kick(dur_s=0.18, amp=0.45):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    f = 48.0 + 95.0 * np.exp(-t * 36.0)
    phase = 2 * math.pi * np.cumsum(f) / SR
    sig = np.sin(phase) * np.exp(-t * 15.0) * np.minimum(1.0, t / 0.002)
    return sig * amp


def soft_hat(dur_s=0.06, amp=0.09, bright=True):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(42 if bright else 7)
    noise = rng.standard_normal(n)
    # Simple high-pass difference filter for silky airy tick
    hp = np.diff(noise, prepend=0.0)
    hp = np.diff(hp, prepend=0.0)
    decay = 55.0 if bright else 30.0
    return hp * np.exp(-t * decay) * amp * 0.35


def whoosh(dur_s=0.42, amp=0.18, upward=True):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(101 if upward else 202)
    noise = rng.standard_normal(n)
    # Bandpass via smoothed envelope modulation + sweeping resonant tone
    smooth = np.convolve(noise, np.ones(18) / 18.0, mode="same")
    hp_mix = noise * 0.45 - smooth * 0.35
    u = t / dur_s
    env = np.sin(math.pi * u) ** 1.6
    f_sweep = (240 + 680 * u) if upward else (760 - 480 * u)
    tone = 0.25 * np.sin(2 * math.pi * np.cumsum(f_sweep) / SR)
    return (hp_mix + tone) * env * amp


def ui_click(amp=0.35):
    n = int(0.055 * SR)
    t = np.arange(n) / SR
    f = 950.0 + 1350.0 * np.exp(-t * 95.0)
    sig = np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t * 70.0)
    return sig * amp


def build_audio(out_wav):
    buf = np.zeros((2, N), dtype=np.float64)

    # 120 BPM groove (1 beat = 0.5s). Joyful light G Major progression:
    # 0.0 - 2.0s: Gmaj7  (G3, B3, D4, F#4)
    # 2.0 - 4.0s: Em9    (E3, G3, B3, D4, F#4)
    # 4.0 - 5.5s: Cmaj9  (C3, G3, D4, E4, B4)
    # 5.5 - 6.5s: D6     (D3, A3, B3, F#4)
    chords = [
        (0.0, 1.95, [196.00, 246.94, 293.66, 369.99], 98.00),
        (2.0, 1.95, [164.81, 246.94, 293.66, 369.99], 82.41),
        (4.0, 1.45, [261.63, 293.66, 329.63, 493.88], 130.81),
        (5.5, 1.00, [293.66, 329.63, 369.99, 493.88], 146.83),
    ]
    for st, d, notes, bass in chords:
        add_stereo(buf, st, rhodes_note(bass, d, amp=0.19), pan=-0.1)
        for idx, f in enumerate(notes):
            pan = -0.35 + idx * 0.23
            add_stereo(buf, st + idx * 0.018, rhodes_note(f, d, amp=0.115), pan=pan)

    # Soft upbeat groove beats + shaker
    beat = 0.5
    t_b = 0.0
    step = 0
    while t_b < DUR - 0.15:
        add_stereo(buf, t_b, soft_kick(0.18, 0.42), pan=0.0)
        if step % 2 == 1:
            add_stereo(buf, t_b, marimba_pluck(392.0, 0.12, 0.09), pan=0.25)
        # Silky 8th-note shakers
        add_stereo(buf, t_b + 0.25, soft_hat(0.055, 0.14, True), pan=0.30)
        if step % 2 == 0 and t_b + 0.125 < DUR - 0.2:
            add_stereo(buf, t_b + 0.125, soft_hat(0.04, 0.07, False), pan=-0.25)
        t_b += beat
        step += 1

    # Cheerful melodic plucks woven across phases
    melody = [
        (0.25, 587.33, -0.2),  # D5
        (0.50, 739.99, 0.2),   # F#5
        (0.75, 783.99, -0.15), # G5
        (1.25, 659.25, 0.15),  # E5
        (1.50, 587.33, 0.0),   # D5
        (3.00, 783.99, -0.2),  # G5
        (3.50, 987.77, 0.25),  # B5
        (3.75, 880.00, -0.1),  # A5
        (4.50, 783.99, 0.15),  # G5
        (4.75, 739.99, -0.2),  # F#5
        (5.00, 783.99, 0.2),   # G5
        (5.50, 987.77, 0.0),   # B5
        (5.75, 1174.66, 0.1),  # D6
    ]
    for st, freq, pan in melody:
        add_stereo(buf, st, marimba_pluck(freq, 0.34, 0.18), pan=pan)

    # Synced UI SFX Layer
    # 1. Opening breeze & bright hero chord
    add_stereo(buf, 0.03, whoosh(0.45, amp=0.24, upward=True), pan=-0.25)
    add_stereo(buf, 0.28, marimba_pluck(1174.66, 0.45, 0.22), pan=0.25)

    # 2. Mouse cursor click on "MULAI BELAJAR" (t = 1.32s)
    add_stereo(buf, 1.32, ui_click(0.38), pan=0.2)
    add_stereo(buf, 1.35, marimba_pluck(880.0, 0.22, 0.16), pan=0.2)

    # 3. Transition swooshing into Bento Features (t = 1.70s)
    add_stereo(buf, 1.65, whoosh(0.35, amp=0.18, upward=True), pan=0.0)

    # 4. Four ascending pops synced to Bento Grid feature cards (1.88, 2.08, 2.28, 2.48s)
    card_freqs = [587.33, 659.25, 783.99, 987.77]
    for idx, f in enumerate(card_freqs):
        add_stereo(buf, 1.88 + idx * 0.20, marimba_pluck(f, 0.24, 0.24), pan=-0.4 + idx * 0.27)

    # 5. Gamified XP Bar sparkle burst (t = 3.20s)
    for idx, f in enumerate([783.99, 987.77, 1174.66, 1479.98]):
        add_stereo(buf, 3.18 + idx * 0.06, marimba_pluck(f, 0.28, 0.16), pan=-0.2 + idx * 0.15)

    # 6. Transition into 8 Friends Mascots (t = 4.20s) + light shuffle ticks
    add_stereo(buf, 4.18, whoosh(0.36, amp=0.20, upward=True), pan=-0.1)
    for i in range(6):
        add_stereo(buf, 4.48 + i * 0.16, marimba_pluck(660 + i * 55, 0.08, 0.10), pan=-0.5 + i * 0.2)

    # 7. Closing lockup bell + smooth outro transition swoosh (5.68s - 6.45s)
    add_stereo(buf, 5.68, marimba_pluck(1174.66, 0.45, 0.22), pan=0.0)
    add_stereo(buf, 6.08, whoosh(0.40, amp=0.20, upward=False), pan=0.2)

    # Gentle edge fades to avoid any clicks
    fade_in = int(0.015 * SR)
    fade_out = int(0.12 * SR)
    buf[:, :fade_in] *= np.linspace(0.0, 1.0, fade_in)
    buf[:, -fade_out:] *= np.linspace(1.0, 0.0, fade_out)

    # Soft limiting + normalize to -1.2 dBFS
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
    build_audio(r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9\harfi_audio.wav")
