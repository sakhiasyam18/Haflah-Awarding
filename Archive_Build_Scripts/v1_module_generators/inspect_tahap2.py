import os
import cv2
import numpy as np

OUT = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9\inspect_tahap2"
os.makedirs(OUT, exist_ok=True)


def make_strip(video_path, out_name, secs):
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    w = int(cap.get(3))
    h = int(cap.get(4))
    tiles = []
    for s in secs:
        cap.set(cv2.CAP_PROP_POS_FRAMES, min(max(0, int(s * fps)), max(0, total - 1)))
        ok, fr = cap.read()
        if ok:
            im = cv2.resize(fr, (360, 202))
            cv2.rectangle(im, (0, 0), (88, 22), (0, 0, 0), -1)
            cv2.putText(im, f"{s:.1f}s", (6, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (100, 255, 160), 1)
            tiles.append(im)
    cap.release()
    if tiles:
        cv2.imwrite(os.path.join(OUT, out_name), np.hstack(tiles))
    print(f"{out_name}: {w}x{h} @ {fps:.2f}fps, {total}f ({total/fps:.2f}s)")


make_strip(r"d:\DAQ GARAPAN\ssstik.io_1796313576919.mp4", "ref_new_ssstik.jpg", [0.4, 1.5, 3.0, 4.5, 6.0, 8.0])

videos = [
    ("06_almumtazah.jpg", r"d:\DAQ GARAPAN\Portoppolio\web Al Mumfazah - Apilkasi pembelajaran Al - Quran interaktifWEB.mp4", [0.5, 3.0, 5.5, 8.5]),
    ("07_hifzflow.jpg", r"d:\DAQ GARAPAN\Portoppolio\Web HIFZFLOWA daptive Quran Memorization.mp4", [0.5, 3.0, 5.5, 8.5]),
    ("08_baitulamanah.jpg", r"d:\DAQ GARAPAN\Portoppolio\WEB Kelola Keuangan Keluarga dengan baitul Amanah.mp4", [0.5, 2.2, 4.2, 6.0]),
    ("09_atsar.jpg", r"d:\DAQ GARAPAN\Portoppolio\gemini_generated_video_d5d8c71c.mp4", [0.5, 3.0, 6.0, 9.0]),
    ("10_fiqihpedia.jpg", r"d:\DAQ GARAPAN\Portoppolio\APP FiqihPedia Apilkasi Fiqih & Quran Islam.mp4", [0.5, 3.0, 6.0, 9.0]),
    ("11_khatin.jpg", r"d:\DAQ GARAPAN\Portoppolio\gemini_generated_video_179109f9.mp4", [0.5, 3.0, 6.0, 9.0]),
    ("12_learningquran.jpg", r"d:\DAQ GARAPAN\Portoppolio\gemini_generated_video_a42b9780.mp4", [0.5, 3.0, 6.0, 9.0]),
    ("13_rizcycle.jpg", r"d:\DAQ GARAPAN\Portoppolio\gemini_generated_video_a6a4d41d.mp4", [10.5, 13.0, 16.0, 19.0]),
]
for out_n, vp, secs in videos:
    make_strip(vp, out_n, secs)
