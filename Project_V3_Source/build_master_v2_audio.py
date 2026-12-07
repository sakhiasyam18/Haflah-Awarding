import math
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audio_studio import SR, add_stereo, pad_note, pluck, kick, hat, click, whoosh, save_wav

OUT_WAV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "master_v2_audio.wav")
DUR = 95.00
BPM = 120.0
BEAT = 60.0 / BPM

# Scene cuts from master_v2.html (exact BND timestamps)
BND = [4.0, 9.0, 12.5, 34.0, 42.0, 50.0, 66.0, 75.0, 81.0]

# Harmonic foundation in D minor / F major (warm modern tech motion score)
D3, E3, F3, G3, A3, Bb3, C4 = 146.83, 164.81, 174.61, 196.00, 220.00, 233.08, 261.63
D4, E4, F4, G4, A4, Bb4, C5 = 293.66, 329.63, 349.23, 392.00, 440.00, 466.16, 523.25
D5, E5, F5, G5, A5 = 587.33, 659.25, 698.46, 783.99, 880.00

DARK_PROG = [
    ([D3, A3, E4, F4], D3 * 0.5),
    ([Bb3 * 0.5, F3, C4, D4], Bb3 * 0.5),
    ([F3, C4, G4, A4], F3 * 0.5),
    ([C4 * 0.5, G3, D4, E4], C4 * 0.5),
]
LIGHT_PROG = [
    ([F3, C4, G4, A4], F3 * 0.5),
    ([C4 * 0.5, G3, D4, E4], C4 * 0.5),
    ([D3, A3, E4, F4], D3 * 0.5),
    ([Bb3 * 0.5, F3, C4, D4], Bb3 * 0.5),
]


def add_chord_pad(buf, start_s, dur_s, freqs, bass_hz, amp_pad=0.085, amp_bass=0.14):
    add_stereo(buf, start_s, pad_note(bass_hz, dur_s, amp=amp_bass), pan=0.0)
    for idx, f in enumerate(freqs):
        add_stereo(buf, start_s + idx * 0.015, pad_note(f, dur_s, amp=amp_pad), pan=-0.38 + idx * 0.25)


def sub_drop(dur_s=0.65, amp=0.38):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    f = 42.0 + 76.0 * np.exp(-t * 8.0)
    return np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t * 4.2) * np.minimum(1.0, t / 0.005) * amp


def spark_chime(freq, amp=0.16):
    base = pluck(freq, 0.42, amp * 0.72)
    ovt = np.zeros_like(base)
    d = int(0.03 * SR)
    tail = pluck(freq * 1.4983, 0.42 - 0.03, amp * 0.35)
    ovt[d : d + len(tail)] = tail[: len(ovt) - d]
    return base + ovt


def flicker_tick(seed=1, amp=0.11):
    n = int(0.035 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(700 + seed)
    noise = rng.standard_normal(n)
    bp = np.diff(noise, prepend=0.0)
    tone = np.sin(2 * math.pi * (1800.0 + seed * 140.0) * t) * 0.45
    return (bp * 0.22 + tone) * np.exp(-t * 95.0) * amp


def build():
    buf = np.zeros((2, int(SR * DUR)), dtype=np.float64)

    # 1. Warm chord bed across all sections (each chord = 2.0s = 4 beats)
    t = 0.0
    bar = 0
    # 0.0 - 4.0: Opening warm suspension
    add_chord_pad(buf, 0.05, 3.90, [D3, A3, E4, A4], D3 * 0.5, amp_pad=0.095, amp_bass=0.15)
    t = 4.0
    while t < 93.0:
        in_light = (9.0 <= t < 12.5) or (50.0 <= t < 66.0) or (75.0 <= t < 81.0)
        prog_tbl = LIGHT_PROG if in_light else DARK_PROG
        freqs, bass = prog_tbl[bar % 4]
        dur_c = min(2.05, 94.4 - t)
        pad_g = 0.075 if t >= 81.0 else (0.092 if in_light else 0.088)
        bass_g = 0.11 if t >= 81.0 else 0.145
        add_chord_pad(buf, t, dur_c, freqs, bass, amp_pad=pad_g, amp_bass=bass_g)
        t += 2.0
        bar += 1

    # 2. Driving 120 BPM groove & bright tech arpeggios during active showcase segments
    step = 0
    tb = 4.0
    ARP = [D5, A4, F4, A4, E5, A4, G4, A4, F5, C5, A4, C5, E5, C5, G4, C5]
    while tb < 90.0:
        # Soft break on s3a (9.0-12.5), s5b (75.0-81.0), and s6 finale (81.0+)
        is_drop_section = (
            (4.0 <= tb < 9.0)
            or (12.5 <= tb < 50.0)
            or (50.0 <= tb < 66.0)
            or (66.0 <= tb < 74.2)
        )
        in_s3a_or_s5b = (9.0 <= tb < 12.5) or (75.0 <= tb < 80.5)
        if is_drop_section:
            # Punchy four-on-the-floor kick
            add_stereo(buf, tb, kick(0.34 if tb >= 12.5 else 0.36), pan=0.0)
            # Crisp 8th offbeat hat & subtle 16th shimmer
            add_stereo(buf, tb + BEAT * 0.5, hat(True, 0.11), pan=0.26)
            if tb + BEAT * 0.25 < DUR - 0.5:
                add_stereo(buf, tb + BEAT * 0.25, hat(False, 0.055), pan=-0.24)
            if tb + BEAT * 0.75 < DUR - 0.5:
                add_stereo(buf, tb + BEAT * 0.75, hat(False, 0.045), pan=0.18)
            # Subtle melodic pluck groove
            f_arp = ARP[step % len(ARP)]
            pan_arp = -0.28 + (step % 4) * 0.18
            add_stereo(buf, tb, pluck(f_arp, 0.22, 0.095), pan=pan_arp)
            if step % 2 == 1:
                add_stereo(buf, tb + BEAT * 0.5, pluck(f_arp * 0.5, 0.18, 0.08), pan=-pan_arp)
        elif in_s3a_or_s5b:
            # Lighter airy rhythm while MacBook is highlighted in white studio
            add_stereo(buf, tb + BEAT * 0.5, hat(True, 0.075), pan=0.22)
            if step % 2 == 0:
                add_stereo(buf, tb, pluck(ARP[step % len(ARP)], 0.28, 0.085), pan=0.0)
        elif 82.8 <= tb < 89.0:
            # Serene resolving slow pulse in CTA finale
            if step % 2 == 0:
                add_stereo(buf, tb, kick(0.20), pan=0.0)
        tb += BEAT
        step += 1

    # 3. Exact SFX & Visual Sync Markers -----------------------------------------

    # [S1] 0.0 - 4.0s: Magnifier morph + Typewriter + Search Click
    add_stereo(buf, 0.55, whoosh(0.55, 0.22, True), pan=0.0)
    # 'UKM ASC DAQ 2026' typed across 1.35..2.65s (13 crisp typing clicks)
    for k in range(13):
        add_stereo(buf, 1.36 + k * 0.095, click(1500 + k * 42, 0.14), pan=-0.12 + k * 0.02)
    # Cursor click + glowing pill ripple at 3.12s
    add_stereo(buf, 3.12, click(920.0, 0.36), pan=0.15)
    add_stereo(buf, 3.16, spark_chime(D5, 0.18), pan=0.0)

    # [S2] 4.0 - 9.0s: Kinetic Typography word hits & micro-glitches
    for idx, kw_t in enumerate([4.00, 4.95, 5.70, 6.60]):
        add_stereo(buf, kw_t, sub_drop(0.42, 0.30 if idx == 0 else 0.22), pan=0.0)
        add_stereo(buf, kw_t + 0.01, flicker_tick(idx + 1, 0.15), pan=-0.2 + idx * 0.14)
        add_stereo(buf, kw_t + 0.02, pluck([D5, F5, A5, D5][idx], 0.28, 0.16), pan=0.25 if idx % 2 else -0.25)

    # [S3a] 9.0 - 12.5s: Studio Laptop 3-screen showcase flip chimes
    for idx, lt_t in enumerate([9.10, 10.05, 11.05]):
        add_stereo(buf, lt_t, spark_chime([F5, G5, A5][idx], 0.14), pan=-0.2 + idx * 0.2)

    # [S3b] 12.5 - 34.0s: 7-item Radial Orbit Carousel (every 3.0s starting at 12.5)
    # frac 0.8..1.0 orbits from 2.4s..3.0s of each slice
    orb_notes = [D5, E5, F5, G5, A5, F5, D5]
    for j in range(7):
        base = 12.5 + j * 3.0
        add_stereo(buf, base + 0.04, spark_chime(orb_notes[j], 0.15), pan=-0.18 if j % 2 else 0.18)
        # B-still crossfade accent (+1.35s)
        add_stereo(buf, base + 1.35, pluck(orb_notes[j] * 1.25, 0.20, 0.09), pan=0.12 if j % 2 else -0.12)
        if j < 6:
            # Orbit wheel swing whoosh at base + 2.42..2.98
            add_stereo(buf, base + 2.42, whoosh(0.45, 0.17, (j % 2 == 0)), pan=-0.25 + (j % 3) * 0.25)
            add_stereo(buf, base + 2.48, click(1380.0 + j * 80.0, 0.14), pan=0.0)

    # [S4a] 34.0 - 42.0s: Diagonal 3D Track pass ticks
    for i in range(6):
        pass_t = 34.8 + i * 1.15
        add_stereo(buf, pass_t, whoosh(0.28, 0.12, True), pan=-0.3 + i * 0.12)
        add_stereo(buf, pass_t + 0.08, pluck([D5, F5, A5, G5, E5, D5][i], 0.22, 0.13), pan=0.2)

    # [S4b] 42.0 - 50.0s: Toggle Switch Snap at 43.40s + 3 pillar boxes
    add_stereo(buf, 43.40, click(1050.0, 0.42), pan=0.0)
    add_stereo(buf, 43.42, spark_chime(A5, 0.22), pan=0.0)
    for idx, pt in enumerate([43.65, 43.90, 44.15]):
        add_stereo(buf, pt, pluck([D5, F5, A5][idx], 0.22, 0.15), pan=-0.28 + idx * 0.28)

    # [S4c] 50.0 - 66.0s: Smartphone Slider (6 phones @ 2.55s step from 50.3s)
    for j in range(6):
        st = 50.3 + j * 2.55
        if j > 0:
            add_stereo(buf, st - 0.55, whoosh(0.42, 0.18, True), pan=-0.25 + (j % 2) * 0.5)
        add_stereo(buf, st + 0.03, spark_chime([F5, G5, A5, Bb4 * 2, A5, F5][j], 0.15), pan=0.0)

    # [S5a] 66.0 - 75.0s: Diagonal Bento Pan + Sweep to White (74.2..74.95s)
    for idx, bt in enumerate([66.4, 68.0, 69.8, 71.6]):
        add_stereo(buf, bt, flicker_tick(20 + idx, 0.10), pan=-0.3 + idx * 0.2)
    add_stereo(buf, 74.18, whoosh(0.75, 0.26, True), pan=0.0)
    add_stereo(buf, 74.45, pad_note(A5, 0.65, amp=0.11), pan=0.0)

    # [S5b] 75.0 - 81.0s: Rotating 3D MacBook Spotlight + Typing 'Pembinaan DAQ UKM ASC UM 2026'
    add_stereo(buf, 75.00, spark_chime(A5, 0.18), pan=0.0)
    for k in range(18):
        add_stereo(buf, 75.65 + k * 0.15, click(1600 + (k % 5) * 90, 0.10), pan=-0.15 + (k % 6) * 0.05)

    # [S6] 81.0 - 95.0s: Dark Emblem Spin + CTA Staggered Reveals + Warm Resolution
    add_stereo(buf, 81.00, sub_drop(0.85, 0.42), pan=0.0)
    add_stereo(buf, 81.20, spark_chime(D5, 0.20), pan=0.0)
    # Electrical neon flicker ticks 82.0..82.65s
    for k in range(4):
        add_stereo(buf, 82.05 + k * 0.15, flicker_tick(40 + k, 0.11), pan=-0.2 + k * 0.12)
    # CTA element reveal chimes synced to u_s6
    cta_cues = [
        (83.40, F5, -0.35),
        (83.90, G5, 0.22),
        (84.35, A5, 0.25),
        (84.80, D5, 0.28),
        (85.40, F5, 0.18),
        (86.00, G5, 0.15),
        (86.35, A5, 0.35),
    ]
    for ts, f, p in cta_cues:
        add_stereo(buf, ts, spark_chime(f, 0.14), pan=p)
    # Warm resolving bell chord across 91.5..94.8s
    add_chord_pad(buf, 89.0, 5.80, [D3, A3, E4, F4], D3 * 0.5, amp_pad=0.11, amp_bass=0.14)
    add_stereo(buf, 92.2, pad_note(A4, 2.50, amp=0.08), pan=0.0)
    add_stereo(buf, 92.5, spark_chime(D5, 0.12), pan=0.0)

    # 4. Global BND Light-Streak Whoosh + Flash Hits at every scene cut -------------
    for idx, b in enumerate(BND):
        add_stereo(buf, b - 0.34, whoosh(0.40, 0.24, upward=(idx % 2 == 0)), pan=-0.18 if idx % 2 else 0.18)
        add_stereo(buf, b, sub_drop(0.38, 0.32), pan=0.0)
        add_stereo(buf, b + 0.01, flicker_tick(90 + idx, 0.14), pan=0.0)

    save_wav(buf, OUT_WAV, fade_in_s=0.02, fade_out_s=0.45)


if __name__ == "__main__":
    build()
