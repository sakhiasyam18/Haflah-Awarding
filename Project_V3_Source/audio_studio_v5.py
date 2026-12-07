import math
import os
import wave
import numpy as np

SR = 44100


def adsr(length, a=0.008, d=0.10, s=0.38, r=0.15):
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
    n_tot = buf.shape[1]
    i0 = int(start_s * SR)
    if i0 >= n_tot or i0 < 0:
        return
    i1 = min(n_tot, i0 + len(sig_mono))
    seg = sig_mono[: i1 - i0] * gain
    l_g = math.cos((pan + 1.0) * math.pi / 4.0)
    r_g = math.sin((pan + 1.0) * math.pi / 4.0)
    buf[0, i0:i1] += seg * l_g
    buf[1, i0:i1] += seg * r_g


def pad_note(freq, dur_s, amp=0.11):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    sig = (
        np.sin(2 * math.pi * freq * t)
        + 0.25 * np.sin(2 * math.pi * freq * 2.0 * t) * np.exp(-t * 2.8)
        + 0.09 * np.sin(2 * math.pi * freq * 3.0 * t) * np.exp(-t * 6.0)
    )
    return sig * adsr(n, a=0.015, d=0.22, s=0.52, r=0.18) * amp


def pluck(freq, dur_s=0.30, amp=0.20):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    sig = (
        np.sin(2 * math.pi * freq * t) * np.exp(-t * 10.5)
        + 0.28 * np.sin(2 * math.pi * freq * 2.0 * t) * np.exp(-t * 20.0)
        + 0.12 * np.sin(2 * math.pi * freq * 3.0 * t) * np.exp(-t * 34.0)
    )
    return sig * np.minimum(1.0, t / 0.0025) * amp


def kick(amp=0.36):
    n = int(0.17 * SR)
    t = np.arange(n) / SR
    f = 48.0 + 96.0 * np.exp(-t * 36.0)
    return np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t * 15.0) * np.minimum(1.0, t / 0.002) * amp


def hat(bright=True, amp=0.10):
    n = int(0.05 * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(404 if bright else 405)
    noise = rng.standard_normal(n)
    hp = np.diff(np.diff(noise, prepend=0.0), prepend=0.0)
    return hp * np.exp(-t * (60.0 if bright else 32.0)) * amp * 0.32


def click(pitch=1250.0, amp=0.26):
    n = int(0.045 * SR)
    t = np.arange(n) / SR
    f = pitch + 950.0 * np.exp(-t * 120.0)
    return np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t * 85.0) * amp


def whoosh(dur_s=0.36, amp=0.19, upward=True, seed=None):
    n = int(dur_s * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng((511 if upward else 512) if seed is None else seed)
    noise = rng.standard_normal(n)
    sm = np.convolve(noise, np.ones(18) / 18.0, mode="same")
    hp = noise * 0.42 - sm * 0.30
    u = t / dur_s
    env = np.sin(math.pi * u) ** 1.55
    f = (260 + 620 * u) if upward else (720 - 440 * u)
    return (hp + 0.24 * np.sin(2 * math.pi * np.cumsum(f) / SR)) * env * amp


def save_wav(buf, out_wav, fade_in_s=0.015, fade_out_s=0.12):
    fi = int(fade_in_s * SR)
    fo = int(fade_out_s * SR)
    if fi > 0:
        buf[:, :fi] *= np.linspace(0.0, 1.0, fi)
    if fo > 0:
        buf[:, -fo:] *= np.linspace(1.0, 0.0, fo)
    # Transparent peak normalization: V4's global tanh curve softened every
    # sample, not just peaks. Keep the mix dynamics and leave 1.8 dB of sample
    # peak headroom for safer AAC/MP4 encoding.
    peak = float(np.max(np.abs(buf))) if buf.size else 0.0
    target_peak = 10.0 ** (-1.8 / 20.0)
    if peak > 1e-12:
        buf = buf * (target_peak / peak)
    pcm = np.clip(buf.T * 32767.0, -32768, 32767).astype(np.int16)
    os.makedirs(os.path.dirname(out_wav), exist_ok=True)
    with wave.open(out_wav, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"Wrote {out_wav} ({buf.shape[1]/SR:.2f}s, {os.path.getsize(out_wav)} bytes)")


def build_product_audio(out_wav, root_hz=261.63, bpm=120.0, pop_times=(1.8, 2.0, 2.2, 2.4), sfx_mode="web"):
    dur = 6.50
    buf = np.zeros((2, int(SR * dur)), dtype=np.float64)
    # 4-chord bright progression relative to root_hz (I - V - vi - IV feel)
    ratios = [1.0, 1.1225, 1.2599, 1.4983]  # root, 2, 3, 5 scale anchors
    chords = [
        (0.00, 1.80, [1.0, 1.2599, 1.4983, 1.8877], 0.5),
        (1.75, 1.95, [0.8909, 1.1225, 1.4983, 1.6818], 0.4454),
        (3.65, 1.85, [0.7492, 1.1225, 1.2599, 1.8877], 0.3746),
        (5.45, 1.05, [1.1225, 1.4983, 1.8877, 2.2449], 0.5612),
    ]
    for st, d, mults, b_mult in chords:
        add_stereo(buf, st, pad_note(root_hz * b_mult, d, amp=0.14), pan=-0.05)
        for idx, m in enumerate(mults):
            add_stereo(buf, st + idx * 0.016, pad_note(root_hz * m, d, amp=0.09), pan=-0.36 + idx * 0.24)

    beat = 60.0 / bpm
    tb = 0.0
    step = 0
    while tb < dur - 0.16:
        add_stereo(buf, tb, kick(0.35), pan=0.0)
        if step % 2 == 1:
            add_stereo(buf, tb, pluck(root_hz * 2.0, 0.12, 0.08), pan=0.25)
        add_stereo(buf, tb + beat * 0.5, hat(True, 0.12), pan=0.28)
        if tb + beat * 0.25 < dur - 0.18:
            add_stereo(buf, tb + beat * 0.25, hat(False, 0.06), pan=-0.24)
        tb += beat
        step += 1

    # Synced SFX markers
    add_stereo(buf, 0.04, whoosh(0.36, 0.20, True), pan=-0.2)
    add_stereo(buf, 0.26, pluck(root_hz * 3.0, 0.40, 0.18), pan=0.2)

    scale = [1.0, 1.1225, 1.2599, 1.4983, 1.6818, 2.0]
    for idx, pt in enumerate(pop_times):
        f = root_hz * 2.0 * scale[idx % len(scale)]
        if sfx_mode == "click_then_pop" and idx == 0:
            add_stereo(buf, pt, click(1100.0, 0.30), pan=0.0)
        else:
            add_stereo(buf, pt, pluck(f, 0.24, 0.20), pan=-0.3 + (idx % 3) * 0.3)

    add_stereo(buf, 5.56, pluck(root_hz * 4.0, 0.50, 0.21), pan=0.0)
    add_stereo(buf, 6.08, whoosh(0.38, 0.19, False), pan=0.2)
    save_wav(buf, out_wav)


def build_opening_audio(out_wav, dur=6.00):
    buf = np.zeros((2, int(SR * dur)), dtype=np.float64)
    # 0.0 - 1.0: Deep warm build pill expand
    add_stereo(buf, 0.05, whoosh(0.55, 0.22, True), pan=0.0)
    add_stereo(buf, 0.10, pad_note(146.83, 2.50, amp=0.16), pan=0.0)
    add_stereo(buf, 0.10, pad_note(220.00, 2.50, amp=0.10), pan=-0.3)
    add_stereo(buf, 0.10, pad_note(293.66, 2.50, amp=0.10), pan=0.3)

    # 1.00 - 2.25: Fast Typewriter clicks for "UKM ASC DAQ 2026" (16 chars / beats)
    for k in range(11):
        add_stereo(buf, 0.96 + k * 0.095, click(1450 + k * 45, 0.17), pan=-0.1 + k * 0.02)

    # 2.22s: Cursor Click + Search Boom -> Hero Flash Drop!
    add_stereo(buf, 2.22, click(920.0, 0.38), pan=0.15)
    add_stereo(buf, 2.48, whoosh(0.42, 0.26, True), pan=0.0)
    add_stereo(buf, 2.60, kick(0.45), pan=0.0)

    # 2.60 - 6.00: Bright Launch Groove into Showcase
    chords = [
        (2.60, 1.75, [293.66, 369.99, 440.00, 554.37], 146.83),
        (4.30, 1.70, [196.00, 293.66, 392.00, 493.88], 98.00),
    ]
    for st, d, notes, bass in chords:
        add_stereo(buf, st, pad_note(bass, d, amp=0.16), pan=0.0)
        for idx, f in enumerate(notes):
            add_stereo(buf, st + idx * 0.015, pad_note(f, d, amp=0.10), pan=-0.35 + idx * 0.23)

    for b in np.arange(2.60, dur - 0.18, 0.50):
        add_stereo(buf, b, kick(0.38), pan=0.0)
        add_stereo(buf, b + 0.25, hat(True, 0.14), pan=0.28)
    for idx, f in enumerate([587.33, 739.99, 880.00, 1174.66]):
        add_stereo(buf, 2.75 + idx * 0.45, pluck(f, 0.35, 0.19), pan=-0.2 + idx * 0.15)

    save_wav(buf, out_wav, fade_in_s=0.015, fade_out_s=0.10)


def build_closing_audio(out_wav, dur=10.00):
    buf = np.zeros((2, int(SR * dur)), dtype=np.float64)
    # Triumphant bright Light-Editorial Finale Progression (120 BPM, G Major / Cmaj9 / D / G)
    chords = [
        (0.00, 2.45, [196.00, 246.94, 293.66, 369.99], 98.00),
        (2.40, 2.45, [261.63, 329.63, 392.00, 493.88], 130.81),
        (4.80, 2.45, [220.00, 293.66, 369.99, 440.00], 110.00),
        (7.20, 2.80, [196.00, 293.66, 392.00, 587.33], 98.00),
    ]
    for st, d, notes, bass in chords:
        add_stereo(buf, st, pad_note(bass, d, amp=0.16), pan=0.0)
        for idx, f in enumerate(notes):
            add_stereo(buf, st + idx * 0.02, pad_note(f, d, amp=0.10), pan=-0.38 + idx * 0.25)

    for b in np.arange(0.0, dur - 0.50, 0.50):
        add_stereo(buf, b, kick(0.36), pan=0.0)
        add_stereo(buf, b + 0.25, hat(True, 0.12), pan=0.25)

    add_stereo(buf, 0.05, whoosh(0.42, 0.20, True), pan=-0.1)
    for idx, f in enumerate([587.33, 659.25, 783.99, 987.77, 1174.66]):
        add_stereo(buf, 1.0 + idx * 0.65, pluck(f, 0.40, 0.18), pan=-0.2 + idx * 0.1)

    # Interactive Schedule & Contact CTA pop clicks
    for pt in [3.2, 3.6, 4.0, 6.2, 6.6]:
        add_stereo(buf, pt, click(1200.0, 0.20), pan=0.15)
    add_stereo(buf, 8.20, pluck(1174.66, 0.85, 0.22), pan=0.0)
    save_wav(buf, out_wav, fade_in_s=0.02, fade_out_s=0.45)


def build_master_soundtrack(out_wav, clip_starts_and_types):
    """Build ONE seamless, continuous evolving stereo soundtrack across the entire master compile!"""
    total_dur = clip_starts_and_types[-1][2]  # end time of last clip
    buf = np.zeros((2, int(SR * total_dur)), dtype=np.float64)

    # Continuous 120 BPM cohesive bed across sections:
    # Opening (0..t_open): atmospheric pluck riser -> drop!
    # Main Show (t_open..t_close): uplifting warm evolving chord cycles (Gmaj7 -> Em9 -> Cmaj9 -> D6, alternating gently into Amaj9/Dmaj9 for fresh color!)
    # Gentle calm dip during QalbuCare segment!
    # Closing CTA: triumphant bright resolve!
    prog_A = [
        ([196.00, 246.94, 293.66, 369.99], 98.00),
        ([164.81, 246.94, 293.66, 369.99], 82.41),
        ([261.63, 293.66, 329.63, 493.88], 130.81),
        ([293.66, 369.99, 440.00, 587.33], 146.83),
    ]
    prog_B = [
        ([220.00, 277.18, 329.63, 415.30], 110.00),
        ([185.00, 277.18, 329.63, 493.88], 92.50),
        ([293.66, 369.99, 440.00, 554.37], 146.83),
        ([246.94, 329.63, 415.30, 554.37], 123.47),
    ]

    # Opening build (0.0 -> 2.45s)
    add_stereo(buf, 0.05, whoosh(0.55, 0.22, True), pan=0.0)
    add_stereo(buf, 0.10, pad_note(146.83, 2.50, 0.15), pan=0.0)
    add_stereo(buf, 0.10, pad_note(220.00, 2.50, 0.09), pan=-0.3)
    for k in range(11):
        add_stereo(buf, 0.96 + k * 0.095, click(1450 + k * 45, 0.17), pan=-0.1 + k * 0.02)
    add_stereo(buf, 2.22, click(920.0, 0.38), pan=0.15)
    add_stereo(buf, 2.48, whoosh(0.45, 0.28, True), pan=0.0)

    # Continuous beat from t=2.60s to total_dur - 1.2s
    qalbu_range = None
    for tag, st, en in clip_starts_and_types:
        if "QalbuCare" in tag:
            qalbu_range = (st, en)

    # 2-second harmonic rhythm bars aligned continuously from 2.60s
    t_cur = 2.60
    bar_idx = 0
    while t_cur < total_dur - 0.5:
        use_b = (bar_idx // 4) % 2 == 1
        notes, bass = (prog_B if use_b else prog_A)[bar_idx % 4]
        bar_len = min(2.05, total_dur - t_cur)
        in_calm = qalbu_range is not None and (qalbu_range[0] <= t_cur <= qalbu_range[1] - 0.5)
        amp_scale = 0.72 if in_calm else 1.0
        add_stereo(buf, t_cur, pad_note(bass, bar_len, 0.14 * amp_scale), pan=0.0)
        for i, f in enumerate(notes):
            add_stereo(buf, t_cur + i * 0.02, pad_note(f, bar_len, 0.088 * amp_scale), pan=-0.38 + i * 0.25)
        t_cur += 2.00
        bar_idx += 1

    # Continuous percussion groove at 120 BPM (0.50s beats), softening softly inside QalbuCare
    tb = 2.60
    step = 0
    while tb < total_dur - 0.90:
        in_calm = qalbu_range is not None and (qalbu_range[0] <= tb <= qalbu_range[1] - 0.3)
        k_amp = 0.18 if in_calm else 0.35
        add_stereo(buf, tb, kick(k_amp), pan=0.0)
        if not in_calm:
            add_stereo(buf, tb + 0.25, hat(True, 0.115), pan=0.26)
            if step % 2 == 0 and tb + 0.125 < total_dur - 1.0:
                add_stereo(buf, tb + 0.125, hat(False, 0.055), pan=-0.24)
        tb += 0.50
        step += 1

    # Segment transition swooshes + micro accents synced to EVERY showcase entry
    for idx, (tag, st, en) in enumerate(clip_starts_and_types):
        if idx > 0:
            add_stereo(buf, max(0.0, st - 0.15), whoosh(0.38, 0.20, True), pan=0.0)
            # Signature highlight note on every product card reveal
            mel_f = [587.33, 659.25, 739.99, 783.99, 880.00, 987.77][idx % 6]
            add_stereo(buf, st + 0.18, pluck(mel_f, 0.38, 0.18), pan=0.15 if idx % 2 else -0.15)
        if "Ritun" in tag:
            add_stereo(buf, st + 0.68, click(780.0, 0.32), pan=-0.1)
            add_stereo(buf, st + 3.44, pluck(1318.51, 0.40, 0.20), pan=0.2)
        elif "DAQDaily" in tag:
            add_stereo(buf, st + 3.64, pluck(1318.51, 0.35, 0.18), pan=0.2)
        elif "HARFI" in tag:
            add_stereo(buf, st + 1.32, click(1050.0, 0.26), pan=0.2)
        elif "Closing" in tag:
            for k, f in enumerate([587.33, 783.99, 987.77, 1174.66]):
                add_stereo(buf, st + 1.2 + k * 0.55, pluck(f, 0.45, 0.17), pan=-0.2 + k * 0.15)
            add_stereo(buf, en - 1.80, pluck(1174.66, 0.95, 0.21), pan=0.0)

    save_wav(buf, out_wav, fade_in_s=0.015, fade_out_s=0.45)
