import os
from audio_studio import build_product_audio, build_opening_audio, build_closing_audio

OUT = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9"

configs = [
    ("10_fiqihpedia_audio.wav", 196.00, 118.0, (0.80, 1.75, 2.70, 3.65), "web"),
    ("11_khatin_audio.wav",     220.00, 116.0, (0.65, 1.35, 2.05, 3.20), "click_then_pop"),
    ("12_learningquran_audio.wav", 261.63, 122.0, (0.65, 1.15, 1.65, 2.15), "web"),
    ("13_rizcycle_audio.wav",   293.66, 120.0, (0.60, 1.45, 2.30, 3.15), "web"),
]
for fn, root, bpm, pts, mode in configs:
    build_product_audio(os.path.join(OUT, fn), root_hz=root, bpm=bpm, pop_times=pts, sfx_mode=mode)

build_opening_audio(os.path.join(OUT, "00_opening_audio.wav"), dur=6.00)
build_closing_audio(os.path.join(OUT, "14_closing_audio.wav"), dur=10.00)
