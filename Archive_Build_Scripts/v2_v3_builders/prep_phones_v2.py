import os
import cv2
import numpy as np

P = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9"
A = os.path.join(P, "master_assets")
CC = os.path.join(P, "clips_cache")


def save(name, im):
    cv2.imwrite(os.path.join(A, name), im, [cv2.IMWRITE_JPEG_QUALITY, 92])


# KHATIN idx56 (1040x646): screen window, ratio 0.5
k = cv2.imread(os.path.join(CC, "11_khatin", "f_0056.jpg"))
save("phone_khatin.jpg", cv2.resize(k[40:660, 340:650], (620, 1240), interpolation=cv2.INTER_LANCZOS4))
# Learning idx60 (980x630)
l = cv2.imread(os.path.join(CC, "12_learningquran", "f_0060.jpg"))
save("phone_learning.jpg", cv2.resize(l[16:636 - 10, 330:640], (620, 1180), interpolation=cv2.INTER_LANCZOS4))
# Inset fiqih / rizcycle to drop old chassis + background corners
f = cv2.imread(os.path.join(CC, "10_fiqihpedia", "f_0060.jpg"))
save("phone_fiqih.jpg", cv2.resize(f[26:700, 22:366], (620, 1210), interpolation=cv2.INTER_LANCZOS4))
r = cv2.imread(os.path.join(CC, "13_rizcycle", "f_0030.jpg"))
save("phone_rizcycle.jpg", cv2.resize(r[30:668, 20:324], (620, 1300), interpolation=cv2.INTER_LANCZOS4))

names = ["ritun", "dzikr", "fiqih", "khatin", "learning", "rizcycle"]
tiles = []
for n in names:
    im = cv2.imread(os.path.join(A, f"phone_{n}.jpg"))
    im = cv2.resize(im, (int(560 * im.shape[1] / im.shape[0]), 560))
    cv2.putText(im, n, (6, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 120), 2)
    tiles.append(im)
h = max(t.shape[0] for t in tiles)
tiles = [cv2.copyMakeBorder(t, 0, h - t.shape[0], 0, 8, cv2.BORDER_CONSTANT, value=(30, 30, 30)) for t in tiles]
cv2.imwrite(os.path.join(P, "phones_sheet.jpg"), np.hstack(tiles), [cv2.IMWRITE_JPEG_QUALITY, 88])
print("phones ready")
