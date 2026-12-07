import math
import os
import sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audio_studio import SR, add_stereo, pad_note, pluck, kick, hat, click, whoosh, save_wav
from build_master_v2_audio import (
    D3, F3, G3, A3, Bb3, C4, D4, E4, F4, G4, A4, Bb4, C5, D5, E5, F5, G5, A5,
    DARK_PROG, LIGHT_PROG, add_chord_pad, sub_drop, spark_chime, flicker_tick, BEAT
)

OUT_WAV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "master_v3_audio.wav")
DUR = 102.00

# Scene cuts from master_v3.html (exact BND timestamps for 15 works)
BND = [4.0, 9.0, 12.5, 34.0, 44.0, 52.0, 73.0, 82.0, 88.0]


def build():
    buf = np.zeros((2, int(SR * DUR)), dtype=np.float64)

    # 1. Warm chord bed across all sections (each chord = 2.0s = 4 beats)
    add_chord_pad(buf, 0.05, 3.90, [D3, A3, E4, A4], D3 * 0.5, amp_pad=0.095, amp_bass=0.15)
    t = 4.0
    bar = 0
    while t < 100.0:
        in_light = (9.0 <= t < 12.5) or (52.0 <= t < 73.0) or (82.0 <= t < 88.0)
        prog_tbl = LIGHT_PROG if in_light else DARK_PROG
        freqs, bass = prog_tbl[bar % 4]
        dur_c = min(2.05, 101.4 - t)
        pad_g = 0.075 if t >= 88.0 else (0.092 if in_light else 0.088)
        bass_g = 0.11 if t >= 88.0 else 0.145
        add_chord_pad(buf, t, dur_c, freqs, bass, amp_pad=pad_g, amp_bass=bass_g)
        t += 2.0
        bar += 1

    # 2. Driving 120 BPM groove & bright tech arpeggios
    step = 0
    tb = 4.0
    ARP = [D5, A4, F4, A4, E5, A4, G4, A4, F5, C5, A4, C5, E5, C5, G4, C5]
    while tb < 97.0:
        is_drop_section = (
            (4.0 <= tb < 9.0)
            or (12.5 <= tb < 52.0)
            or (52.0 <= tb < 73.0)
            or (73.0 <= tb < 81.2)
        )
        in_s3a_or_s5b = (9.0 <= tb < 12.5) or (82.0 <= tb < 87.5)
        if is_drop_section:
            add_stereo(buf, tb, kick(0.34 if tb >= 12.5 else 0.36), pan=0.0)
            add_stereo(buf, tb + BEAT * 0.5, hat(True, 0.11), pan=0.26)
            if tb + BEAT * 0.25 < DUR - 0.5:
                add_stereo(buf, tb + BEAT * 0.25, hat(False, 0.055), pan=-0.24)
            if tb + BEAT * 0.75 < DUR - 0.5:
                add_stereo(buf, tb + BEAT * 0.75, hat(False, 0.045), pan=0.18)
            f_arp = ARP[step % len(ARP)]
            pan_arp = -0.28 + (step % 4) * 0.18
            add_stereo(buf, tb, pluck(f_arp, 0.22, 0.095), pan=pan_arp)
            if step % 2 == 1:
                add_stereo(buf, tb + BEAT * 0.5, pluck(f_arp * 0.5, 0.18, 0.08), pan=-pan_arp)
        elif in_s3a_or_s5b:
            add_stereo(buf, tb + BEAT * 0.5, hat(True, 0.075), pan=0.22)
            if step % 2 == 0:
                add_stereo(buf, tb, pluck(ARP[step % len(ARP)], 0.28, 0.085), pan=0.0)
        elif 89.8 <= tb < 96.0:
            if step % 2 == 0:
                add_stereo(buf, tb, kick(0.20), pan=0.0)
        tb += BEAT
        step += 1

    # 3. Exact SFX & Visual Sync Markers -----------------------------------------

    # [S1] 0.0 - 4.0s: Magnifier morph + Typewriter ('Pembinaan DAQ 2026') + Click
    add_stereo(buf, 0.55, whoosh(0.55, 0.22, True), pan=0.0)
    for k in range(14):
        add_stereo(buf, 1.36 + k * 0.09, click(1500 + k * 40, 0.14), pan=-0.12 + k * 0.018)
    add_stereo(buf, 3.12, click(920.0, 0.36), pan=0.15)
    add_stereo(buf, 3.16, spark_chime(D5, 0.18), pan=0.0)

    # [S2] 4.0 - 9.0s: Kinetic Typography word hits & micro-glitches
    for idx, kw_t in enumerate([4.00, 4.95, 5.70, 6.60]):
        add_stereo(buf, kw_t, sub_drop(0.42, 0.30 if idx == 0 else 0.22), pan=0.0)
        add_stereo(buf, kw_t + 0.01, flicker_tick(idx + 1, 0.15), pan=-0.2 + idx * 0.14)
        add_stereo(buf, kw_t + 0.02, pluck([D5, F5, A5, D5][idx], 0.28, 0.16), pan=0.25 if idx % 2 else -0.25)

    # [S3a] 9.0 - 12.5s: Studio Laptop 3-screen flip chimes
    for idx, lt_t in enumerate([9.10, 10.05, 11.05]):
        add_stereo(buf, lt_t, spark_chime([F5, G5, A5][idx], 0.14), pan=-0.2 + idx * 0.2)

    # [S3b] 12.5 - 34.0s: 7-item Radial Orbit Carousel (every 3.0s)
    orb_notes = [D5, E5, F5, G5, A5, F5, D5]
    for j in range(7):
        base = 12.5 + j * 3.0
        add_stereo(buf, base + 0.04, spark_chime(orb_notes[j], 0.15), pan=-0.18 if j % 2 else 0.18)
        add_stereo(buf, base + 1.35, pluck(orb_notes[j] * 1.25, 0.20, 0.09), pan=0.12 if j % 2 else -0.12)
        if j < 6:
            add_stereo(buf, base + 2.42, whoosh(0.45, 0.17, (j % 2 == 0)), pan=-0.25 + (j % 3) * 0.25)
            add_stereo(buf, base + 2.48, click(1380.0 + j * 80.0, 0.14), pan=0.0)

    # [S4a] 34.0 - 44.0s: Diagonal 3D Track pass ticks (8 apps)
    track_notes = [D5, F5, A5, G5, E5, D5, F5, A5]
    for i in range(8):
        pass_t = 34.8 + i * 1.12
        add_stereo(buf, pass_t, whoosh(0.28, 0.12, True), pan=-0.3 + i * 0.08)
        add_stereo(buf, pass_t + 0.08, pluck(track_notes[i], 0.22, 0.13), pan=0.2)

    # [S4b] 44.0 - 52.0s: Toggle Switch Snap at 45.40s + 3 pillar boxes
    add_stereo(buf, 45.40, click(1050.0, 0.42), pan=0.0)
    add_stereo(buf, 45.42, spark_chime(A5, 0.22), pan=0.0)
    for idx, pt in enumerate([45.65, 45.90, 46.15]):
        add_stereo(buf, pt, pluck([D5, F5, A5][idx], 0.22, 0.15), pan=-0.28 + idx * 0.28)

    # [S4c] 52.0 - 73.0s: Smartphone Slider (8 phones @ 2.55s step from 52.3s)
    slider_notes = [F5, G5, A5, Bb4 * 2, A5, F5, G5, A5]
    for j in range(8):
        st = 52.3 + j * 2.55
        if j > 0:
            add_stereo(buf, st - 0.55, whoosh(0.42, 0.18, True), pan=-0.25 + (j % 2) * 0.5)
        add_stereo(buf, st + 0.03, spark_chime(slider_notes[j], 0.15), pan=0.0)

    # [S5a] 73.0 - 82.0s: Diagonal Bento Pan + Sweep to White (81.2..81.95s)
    for idx, bt in enumerate([73.4, 75.0, 76.8, 78.6]):
        add_stereo(buf, bt, flicker_tick(20 + idx, 0.10), pan=-0.3 + idx * 0.2)
    add_stereo(buf, 81.18, whoosh(0.75, 0.26, True), pan=0.0)
    add_stereo(buf, 81.45, pad_note(A5, 0.65, amp=0.11), pan=0.0)

    # [S5b] 82.0 - 88.0s: Rotating 3D MacBook Spotlight + Typing 'Pembinaan DAQ UKM ASC UM 2026'
    add_stereo(buf, 82.00, spark_chime(A5, 0.18), pan=0.0)
    for k in range(18):
        add_stereo(buf, 82.65 + k * 0.15, click(1600 + (k % 5) * 90, 0.10), pan=-0.15 + (k % 6) * 0.05)

    # [S6] 88.0 - 102.0s: Dark Emblem Spin + CTA Staggered Reveals + Warm Resolution
    add_stereo(buf, 88.00, sub_drop(0.85, 0.42), pan=0.0)
    add_stereo(buf, 88.20, spark_chime(D5, 0.20), pan=0.0)
    for k in range(4):
        add_stereo(buf, 89.05 + k * 0.15, flicker_tick(40 + k, 0.11), pan=-0.2 + k * 0.12)
    cta_cues = [
        (90.40, F5, -0.35),
        (90.90, G5, 0.22),
        (91.35, A5, 0.25),
        (91.80, D5, 0.28),
        (92.40, F5, 0.18),
        (93.00, G5, 0.15),
        (93.35, A5, 0.35),
    ]
    for ts, f, p in cta_cues:
        add_stereo(buf, ts, spark_chime(f, 0.14), pan=p)
    add_chord_pad(buf, 96.0, 5.80, [D3, A3, E4, F4], D3 * 0.5, amp_pad=0.11, amp_bass=0.14)
    add_stereo(buf, 99.2, pad_note(A4, 2.50, amp=0.08), pan=0.0)
    add_stereo(buf, 99.5, spark_chime(D5, 0.12), pan=0.0)

    # 4. Global BND Light-Streak Whoosh + Flash Hits at every scene cut
    for idx, b in enumerate(BND):
        add_stereo(buf, b - 0.34, whoosh(0.40, 0.24, upward=(idx % 2 == 0)), pan=-0.18 if idx % 2 else 0.18)
        add_stereo(buf, b, sub_drop(0.38, 0.32), pan=0.0)
        add_stereo(buf, b + 0.01, flicker_tick(90 + idx, 0.14), pan=0.0)

    save_wav(buf, OUT_WAV, fade_in_s=0.02, fade_out_s=0.45)


if __name__ == "__main__":
    build()
