import os
import shutil
import subprocess
import sys
import wave

import imageio_ffmpeg
import numpy as np

P = os.path.dirname(os.path.abspath(__file__))
ROOT_D = os.path.dirname(P)
sys.path.insert(0, P)
from audio_studio_v5 import SR, add_stereo, click, save_wav, whoosh  # noqa: E402

DUR = 104.00
OUT_WAV = os.path.join(P, "master_v5_audio.wav")

SRC_CLIPS = {
    "theme": os.path.join(ROOT_D, "20261204_131455.MP4"),
    "intro": os.path.join(ROOT_D, "ssstik.io_1796354082370.mp4"),
    "geser": os.path.join(ROOT_D, "ssstik.io_1796353406525.mp4"),
}


def load_mp4_stereo(mp4_path, tmp_dir):
    if not os.path.exists(mp4_path):
        raise FileNotFoundError(f"Missing audio source: {mp4_path}")
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    wav_tmp = os.path.join(tmp_dir, os.path.basename(mp4_path) + ".wav")
    cmd = [ffmpeg, "-y", "-i", mp4_path, "-vn", "-ac", "2", "-ar", str(SR), "-f", "wav", wav_tmp]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg extract failed for {mp4_path}:\n{res.stderr[-800:]}")
    with wave.open(wav_tmp, "rb") as w:
        nf = w.getnframes()
        raw = np.frombuffer(w.readframes(nf), dtype=np.int16).astype(np.float64) / 32768.0
    return np.vstack([raw[0::2], raw[1::2]])


def slc(arr, t0, t1):
    i0 = max(0, int(round(t0 * SR)))
    i1 = min(arr.shape[1], int(round(t1 * SR)))
    if i1 <= i0:
        return np.zeros((2, 0), dtype=np.float64)
    return arr[:, i0:i1].copy()


def fade_io(sig, fade_in_s=0.02, fade_out_s=0.02):
    out = sig.copy()
    n = out.shape[1]
    if fade_in_s > 0:
        ni = min(n, int(round(fade_in_s * SR)))
        if ni > 0:
            env = np.sin(np.linspace(0, np.pi * 0.5, ni)) ** 2
            out[:, :ni] *= env
    if fade_out_s > 0:
        no = min(n, int(round(fade_out_s * SR)))
        if no > 0:
            env = np.cos(np.linspace(0, np.pi * 0.5, no)) ** 2
            out[:, n - no :] *= env
    return out


def mix_at(dst, t0, src, gain=1.0):
    if src.shape[1] == 0:
        return
    i0 = int(round(t0 * SR))
    if i0 < 0:
        src = src[:, -i0:]
        i0 = 0
    if i0 >= dst.shape[1]:
        return
    n = min(src.shape[1], dst.shape[1] - i0)
    if n > 0:
        dst[:, i0 : i0 + n] += src[:, :n] * gain


def highpass_1pole(sig, cutoff_hz=320.0):
    dt = 1.0 / SR
    rc = 1.0 / (2.0 * np.pi * cutoff_hz)
    alpha = rc / (rc + dt)
    out = np.zeros_like(sig)
    for ch in range(sig.shape[0]):
        x = sig[ch]
        y = np.zeros_like(x)
        prev_y = 0.0
        prev_x = x[0] if len(x) else 0.0
        for i in range(1, len(x)):
            prev_y = alpha * (prev_y + x[i] - prev_x)
            y[i] = prev_y
            prev_x = x[i]
        out[ch] = y
    return out


def apply_gain_env(buf, t_a, t_b, depth_db=-2.5, attack_s=0.20, release_s=0.30):
    i_a = max(0, int(round(t_a * SR)))
    i_b = min(buf.shape[1], int(round(t_b * SR)))
    if i_b <= i_a:
        return
    na = min(int(round(attack_s * SR)), (i_b - i_a) // 2)
    nr = min(int(round(release_s * SR)), (i_b - i_a) // 2)
    g_lo = 10.0 ** (depth_db / 20.0)
    env = np.full(i_b - i_a, g_lo, dtype=np.float64)
    if na > 0:
        env[:na] = 1.0 + (g_lo - 1.0) * (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, na)))
    if nr > 0:
        env[-nr:] = g_lo + (1.0 - g_lo) * (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, nr)))
    buf[:, i_a:i_b] *= env


def build():
    tmp_dir = os.path.join(P, "_tmp_aud_v5")
    os.makedirs(tmp_dir, exist_ok=True)
    try:
        clips = {k: load_mp4_stereo(v, tmp_dir) for k, v in SRC_CLIPS.items()}
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    # Normalize theme chorus RMS to clean broadcast body (~0.24)
    theme = clips["theme"]
    ch_rms = float(np.sqrt(np.mean(slc(theme, 28.0, 62.0) ** 2))) + 1e-9
    g_theme = 0.24 / ch_rms

    n_total = int(round(DUR * SR))
    bed = np.zeros((2, n_total), dtype=np.float64)
    sfx = np.zeros((2, n_total), dtype=np.float64)

    # ------------------------------------------------------------------
    # 1. SINGLE UNIFIED MAIN THEME (20261204_131455.MP4 @ 115.0 BPM)
    #    1 bar = 2.08696s | 2 bars = 4.1739s | 4 bars = 8.3478s | 8 bars = 16.6956s
    # ------------------------------------------------------------------
    # [S1 0.00..6.00s + S2..S3a 6.00..14.35s]:
    # Intro pluck [5.34..11.34] -> Verse beat drop hits EXACTLY at t = 6.00s (S2!)
    # Runs 4 clean Verse bars [11.34..19.69] through t = 14.35s (S3b start!)
    p1 = fade_io(slc(theme, 5.34, 19.91), fade_in_s=0.14, fade_out_s=0.22)
    mix_at(bed, 0.00, p1, gain=g_theme)

    # [S3b 14.35s .. S4c 74.87s]: 60.52s COMPLETELY CONTINUOUS UNCUT PERFORMANCE!
    # Smooth 0.22s equal-power bar overlap (19.69 -> 23.85 skips 2 Verse bars cleanly):
    # -> Pre-chorus build [23.85..28.02] -> FULL Chorus 1 [28.02..63.50] across S3b/S4a/S4b
    # -> Natural Piano & Chimes Breakdown [63.50..84.37] covering the ENTIRE S4c Light Glass Phones!
    p2 = fade_io(slc(theme, 23.85, 84.59), fade_in_s=0.22, fade_out_s=0.22)
    mix_at(bed, 14.35, p2, gain=g_theme)

    # [S5a 74.87s .. 83.22s]: Chorus 2 Drop [84.37..92.72] (4 bars) hits right on S5a SDH Collage!
    p3 = fade_io(slc(theme, 84.37, 92.94), fade_in_s=0.22, fade_out_s=0.22)
    mix_at(bed, 74.87, p3, gain=g_theme)

    # [S5b..S6 83.22s .. 104.00s]: Final 4 bars of Chorus 2 [109.41..117.76] flowing UNCUT into
    # the song's natural warm Piano Outro [117.76..130.19] right as S6 CTA card lands (~91.6s)!
    p4 = fade_io(slc(theme, 109.41, 130.19), fade_in_s=0.22, fade_out_s=1.40)
    mix_at(bed, 83.22, p4, gain=g_theme)

    # Subtle breathing space for light scenes & typing without breaking continuity.
    apply_gain_env(bed, 2.15, 4.95, depth_db=-2.2, attack_s=0.20, release_s=0.40)
    apply_gain_env(bed, 11.00, 14.35, depth_db=-1.6, attack_s=0.22, release_s=0.25)
    # Brief, gentle music pockets around important UI moments. Duck the music
    # bed only; SFX remain untouched and therefore stay clear in the mix.
    for cue_t in (1.32, 5.05, 47.40, 54.00, 84.00, 90.00):
        apply_gain_env(bed, max(0.0, cue_t - 0.10), min(DUR, cue_t + 0.36),
                       depth_db=-1.0, attack_s=0.07, release_s=0.26)

    # ------------------------------------------------------------------
    # 2. CLEAN, POLISHED UI SFX (Intro clicks, chimes & subtle air swishes ONLY)
    # ------------------------------------------------------------------
    intro_pk = float(np.max(np.abs(clips["intro"]))) + 1e-9
    g_in = 0.42 / intro_pk  # -2.4 dB vs V4: more headroom for layered SFX

    whoosh_in = fade_io(slc(clips["intro"], 0.04, 0.42), 0.02, 0.06) * (g_in * 0.65)
    clicks_pool = [
        fade_io(slc(clips["intro"], 0.48, 0.62), 0.004, 0.03) * (g_in * 0.85),
        fade_io(slc(clips["intro"], 0.63, 0.76), 0.004, 0.03) * (g_in * 0.85),
        fade_io(slc(clips["intro"], 0.77, 0.90), 0.004, 0.03) * (g_in * 0.85),
        fade_io(slc(clips["intro"], 1.02, 1.16), 0.004, 0.03) * (g_in * 0.80),
        fade_io(slc(clips["intro"], 14.18, 14.32), 0.004, 0.03) * (g_in * 0.75),
    ]
    chime_bright = fade_io(slc(clips["intro"], 1.62, 2.25), 0.01, 0.16) * (g_in * 0.82)
    mouse_snap = fade_io(slc(clips["intro"], 14.80, 15.10), 0.004, 0.05) * (g_in * 0.85)

    # Gentle high-pass airy transition swipe (NO 808/beat bleed!)
    air_swipe = highpass_1pole(fade_io(slc(clips["geser"], 0.08, 1.12), 0.08, 0.14), cutoff_hz=360.0) * 0.34

    # [S1] Subtle opening word air + DAQ emblem bell + keyboard typing ('Pembinaan DAQ 2026')
    mix_at(sfx, 0.02, whoosh_in, gain=0.70)
    mix_at(sfx, 1.32, chime_bright, gain=0.78)
    for k in range(18):
        tk = 2.25 + k * (1.28 / 18.0)
        mix_at(sfx, tk, clicks_pool[k % len(clicks_pool)], gain=0.90)
        add_stereo(sfx, tk, click(1780.0 + (k % 4) * 90.0, 0.045), pan=-0.16 + (k % 5) * 0.08)

    # [S1] Search confirm click + bell chime -> S2 drop
    mix_at(sfx, 5.05, mouse_snap, gain=0.90)
    mix_at(sfx, 5.08, chime_bright, gain=0.88)

    # Silky transition swipes. Each generated whoosh gets a deterministic but
    # different noise seed, avoiding the exact same texture at every scene cut.
    cut_events = [(6.00, 0.42), (14.50, 0.34), (36.00, 0.38), (46.00, 0.32),
                  (54.00, 0.38), (75.00, 0.40), (84.00, 0.34), (90.00, 0.38)]
    for idx, (cut_t, g_sw) in enumerate(cut_events):
        swipe = whoosh(0.78, 0.105, True, seed=620 + idx)
        add_stereo(sfx, cut_t - 0.62, swipe, gain=g_sw, pan=(-0.12 if idx % 2 == 0 else 0.12))

    # [S4a] Track-card focus changes: tiny tactile accents, deliberately sparse.
    for idx, st_t in enumerate((38.86, 39.63, 40.28, 40.87, 41.46, 42.08, 42.78, 43.72)):
        add_stereo(sfx, st_t, click(1120.0 + (idx % 3) * 120.0, 0.032),
                   pan=-0.18 + (idx % 4) * 0.12)

    # [S4c] Light-glass app carousel: short airy swishes, not hard clicks.
    for idx, st_t in enumerate((58.0, 60.4, 62.8, 65.2, 67.6, 70.0, 72.0)):
        add_stereo(sfx, st_t, whoosh(0.24, 0.052, idx % 2 == 0, seed=710 + idx),
                   pan=-0.20 + (idx % 5) * 0.10)

    # [S5a] Photo/paper collage: four grouped soft texture accents rather than
    # one loud impact for every card in the rapid 15-card cascade.
    for idx, st_t in enumerate((75.12, 76.10, 77.18, 78.30)):
        mix_at(sfx, st_t, clicks_pool[(idx + 1) % len(clicks_pool)], gain=0.22)
    for idx, st_t in enumerate((79.42, 81.25, 83.02)):
        add_stereo(sfx, st_t, whoosh(0.52, 0.075, True, seed=820 + idx),
                   pan=(-0.16 if idx % 2 == 0 else 0.16))

    # [S3a] Gentle MacBook screen swishes (11.00, 12.05, 13.10s)
    for st_t in (11.00, 12.05, 13.10):
        add_stereo(sfx, st_t, whoosh(0.28, 0.06, True), pan=0.0)

    # [S4b] Toggle ON tactile snap + sparkle chime (ts=45.4 -> t=47.40s)
    mix_at(sfx, 47.40, mouse_snap, gain=0.80)
    mix_at(sfx, 47.43, chime_bright, gain=0.58)

    # [S5b] Soft keyboard ticks synced to typing on 3D MacBook screen (85.0..87.55s)
    for k in range(14):
        tk = 85.00 + k * 0.17
        mix_at(sfx, tk, clicks_pool[k % len(clicks_pool)], gain=0.30)

    # [S6] Subtle closing DAQ emblem chime (90.00s)
    mix_at(sfx, 90.00, chime_bright, gain=0.68)

    # ------------------------------------------------------------------
    # 3. SUM & EXPORT 44.1 kHz STEREO WAV
    # ------------------------------------------------------------------
    mix = bed + sfx
    save_wav(mix, OUT_WAV, fade_in_s=0.015, fade_out_s=1.40)
    rms_all = float(np.sqrt(np.mean(mix ** 2)))
    print(f"UNIFIED MIX OK: {OUT_WAV} ({os.path.getsize(OUT_WAV)} bytes, dur={mix.shape[1]/SR:.2f}s, rms={rms_all:.3f})")


if __name__ == "__main__":
    build()
