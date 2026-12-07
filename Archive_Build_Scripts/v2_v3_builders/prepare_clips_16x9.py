import os
import cv2
import numpy as np

CACHE_ROOT = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9\clips_cache"
os.makedirs(CACHE_ROOT, exist_ok=True)

N_OUT = 195  # 6.50s @ 30fps

SPECS = [
    # (folder_name, video_path, t_start, t_end, crop(x0,y0,x1,y1), target_size(w,h))
    ("06_almumtazah", r"d:\DAQ GARAPAN\Portoppolio\web Al Mumfazah - Apilkasi pembelajaran Al - Quran interaktifWEB.mp4", 0.35, 9.65, (0, 66, 1280, 684), (1200, 580)),
    ("07_hifzflow", r"d:\DAQ GARAPAN\Portoppolio\Web HIFZFLOWA daptive Quran Memorization.mp4", 0.25, 9.75, (0, 66, 1280, 684), (1200, 580)),
    # STRICT TRIM <= 6.32s so zero Pembinaan DAQ tab bleed!
    ("08_baitulamanah", r"d:\DAQ GARAPAN\Portoppolio\WEB Kelola Keuangan Keluarga dengan baitul Amanah.mp4", 0.20, 6.25, (0, 66, 1280, 684), (1120, 540)),
    ("09_atsar", r"d:\DAQ GARAPAN\Portoppolio\gemini_generated_video_d5d8c71c.mp4", 0.25, 9.75, (80, 0, 1200, 720), (960, 617)),
    ("10_fiqihpedia", r"d:\DAQ GARAPAN\Portoppolio\APP FiqihPedia Apilkasi Fiqih & Quran Islam.mp4", 0.25, 9.75, (446, 0, 834, 720), (388, 720)),
    ("11_khatin", r"d:\DAQ GARAPAN\Portoppolio\gemini_generated_video_179109f9.mp4", 0.25, 9.75, (60, 0, 1220, 720), (1040, 646)),
    ("12_learningquran", r"d:\DAQ GARAPAN\Portoppolio\gemini_generated_video_a42b9780.mp4", 0.25, 9.75, (80, 0, 1200, 720), (980, 630)),
    ("13_rizcycle", r"d:\DAQ GARAPAN\Portoppolio\gemini_generated_video_a6a4d41d.mp4", 10.25, 19.75, (468, 14, 812, 704), (344, 690)),
]

for name, vp, ts, te, (x0, y0, x1, y1), (tw, th) in SPECS:
    out_dir = os.path.join(CACHE_ROOT, name)
    os.makedirs(out_dir, exist_ok=True)
    cap = cv2.VideoCapture(vp)
    fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    # Map target 195 frames smoothly onto [ts, te]
    times = np.linspace(ts, te, N_OUT)
    prev_idx = -1
    cached = None
    for i, sec in enumerate(times):
        f_idx = min(max(0, int(round(sec * fps))), total - 1)
        if f_idx != prev_idx:
            cap.set(cv2.CAP_PROP_POS_FRAMES, f_idx)
            ok, fr = cap.read()
            if ok:
                crop = fr[y0:y1, x0:x1]
                cached = cv2.resize(crop, (tw, th), interpolation=cv2.INTER_LANCZOS4)
                prev_idx = f_idx
        if cached is not None:
            cv2.imwrite(os.path.join(out_dir, f"f_{i:04d}.jpg"), cached, [cv2.IMWRITE_JPEG_QUALITY, 92])
    cap.release()
    print(f"Prepared {name}: {N_OUT} frames @ {tw}x{th}")
