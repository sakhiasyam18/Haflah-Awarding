import os
import shutil
import cv2
import numpy as np

P = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9"
OUT = os.path.join(P, "master_assets")
SRC = r"d:\DAQ GARAPAN\Output_16x9"
os.makedirs(OUT, exist_ok=True)

# key: (file, tA, tB, x0, y0, w, h)  -> all crops keep aspect 1800:920
STILLS = {
    "harfi":      ("01_HARFI.mp4",        1.0, 3.4, 60, 84, 1800, 920),
    "daqdaily":   ("02_DAQDaily.mp4",     1.2, 3.4, 60, 84, 1800, 920),
    "qalbucare":  ("03_QalbuCare.mp4",    2.4, 4.3, 60, 84, 1800, 920),
    "ritun":      ("04_Ritun.mp4",        1.0, 3.2, 60, 96, 1800, 920),
    "dzikr":      ("05_DZIKR.mp4",        2.9, 4.7, 60, 84, 1800, 920),
    "almumtazah": ("06_AlMumtazah.mp4",   2.0, 4.6, 60, 84, 1800, 920),
    "hifzflow":   ("07_HIFZFLOW.mp4",     2.0, 4.2, 60, 84, 1800, 920),
    "baitul":     ("08_BaitulAmanah.mp4", 2.0, 4.2, 60, 84, 1800, 920),
    "atsar":      ("09_Atsar.mp4",        2.0, 4.2, 60, 84, 1800, 920),
    "fiqih":      ("10_FiqihPedia.mp4",   2.0, 4.2, 60, 84, 1800, 920),
    "khatin":     ("11_KHATIN.mp4",       2.0, 4.2, 60, 84, 1800, 920),
    "learning":   ("12_LearningQuran.mp4", 2.0, 4.2, 60, 84, 1800, 920),
    "rizcycle":   ("13_Rizcycle.mp4",     2.0, 4.2, 180, 200, 1560, 797),
}

tiles = []
for k, (fn, ta, tb, x0, y0, w, h) in STILLS.items():
    cap = cv2.VideoCapture(os.path.join(SRC, fn))
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    for tag, ts in (("A", ta), ("B", tb)):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(ts * fps))
        ok, fr = cap.read()
        if not ok:
            raise RuntimeError(f"read fail {k} {ts}")
        crop = fr[y0:y0 + h, x0:x0 + w]
        crop = cv2.resize(crop, (1400, 715), interpolation=cv2.INTER_AREA)
        cv2.imwrite(os.path.join(OUT, f"still_{k}_{tag}.jpg"), crop, [cv2.IMWRITE_JPEG_QUALITY, 90])
        if tag == "A":
            t = cv2.resize(crop, (320, 164))
            cv2.putText(t, k, (6, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 255, 120), 2)
            tiles.append(t)
    cap.release()
while len(tiles) % 4:
    tiles.append(np.zeros_like(tiles[0]))
rows = [np.hstack(tiles[i:i + 4]) for i in range(0, len(tiles), 4)]
cv2.imwrite(os.path.join(P, "assets_stills_sheet.jpg"), np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 88])

# Portrait / phone-ish candidates from the pre-cut clip caches
CC = os.path.join(P, "clips_cache")
shutil.copy(os.path.join(CC, "10_fiqihpedia", "f_0060.jpg"), os.path.join(OUT, "phone_fiqih.jpg"))
shutil.copy(os.path.join(CC, "13_rizcycle", "f_0030.jpg"), os.path.join(OUT, "phone_rizcycle.jpg"))
for k, folder, idxs in (("khatin", "11_khatin", (40, 56, 120)), ("learning", "12_learningquran", (40, 60, 100))):
    row = []
    for i in idxs:
        im = cv2.imread(os.path.join(CC, folder, f"f_{i:04d}.jpg"))
        im = cv2.resize(im, (520, int(520 * im.shape[0] / im.shape[1])))
        cv2.putText(im, f"{k} idx{i}", (6, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 120), 2)
        row.append(im)
    cv2.imwrite(os.path.join(P, f"cand_{k}.jpg"), np.hstack(row), [cv2.IMWRITE_JPEG_QUALITY, 88])
print("stills + candidates done")
