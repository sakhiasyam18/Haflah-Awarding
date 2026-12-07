import os
from audio_studio import build_product_audio

OUT = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9"

configs = [
    ("06_almumtazah_audio.wav", 196.00, 120.0, (0.75, 1.35, 1.95, 2.55), "web"),
    ("07_hifzflow_audio.wav",   220.00, 120.0, (0.85, 1.35, 1.85, 2.35, 2.85), "web"),
    ("08_baitulamanah_audio.wav", 246.94, 120.0, (0.70, 1.35, 1.90, 2.50), "click_then_pop"),
    ("09_atsar_audio.wav",      261.63, 118.0, (1.20, 2.25, 3.30, 4.10), "web"),
]
for fn, root, bpm, pts, mode in configs:
    build_product_audio(os.path.join(OUT, fn), root_hz=root, bpm=bpm, pop_times=pts, sfx_mode=mode)
