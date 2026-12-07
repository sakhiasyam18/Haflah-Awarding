import os
import cv2
import numpy as np

# Measure exact phone crop regions for FiqihPedia (t=3.0s) and Rizcycle (t=10.8s)
OUT = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9\inspect_tahap2"

def check_crop(vp, sec, crops, out_name):
    cap = cv2.VideoCapture(vp)
    fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
    cap.set(cv2.CAP_PROP_POS_FRAMES, int(sec * fps))
    ok, f = cap.read()
    cap.release()
    if ok:
        vis = f.copy()
        for (x0, y0, x1, y1) in crops:
            cv2.rectangle(vis, (x0, y0), (x1, y1), (0, 255, 0), 3)
        cv2.imwrite(os.path.join(OUT, out_name), vis)

check_crop(r"d:\DAQ GARAPAN\Portoppolio\APP FiqihPedia Apilkasi Fiqih & Quran Islam.mp4", 3.0, [(455, 8, 825, 712)], "crop_fiqih.jpg")
check_crop(r"d:\DAQ GARAPAN\Portoppolio\gemini_generated_video_a6a4d41d.mp4", 10.8, [(475, 16, 805, 704)], "crop_riz.jpg")
print("Saved crop checks")
