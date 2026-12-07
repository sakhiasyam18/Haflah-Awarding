import re
import zlib
import cv2

pdf_path = r"d:\DAQ GARAPAN\proposal\DAQ_DAQDaily_CITRA NURMAGUMITA SANI (1).pdf"
data = open(pdf_path, "rb").read()
urls = set(re.findall(rb"https?://[^\s\)\>\]\"]+", data))
for m in re.finditer(rb"stream[\r\n]+(.*?)[\r\n]+endstream", data, re.S):
    try:
        dec = zlib.decompress(m.group(1))
        urls.update(re.findall(rb"https?://[^\s\)\>\]\"]+", dec))
    except Exception:
        pass
print("PDF URLs:", sorted(u.decode("utf-8", "ignore") for u in urls))

cap = cv2.VideoCapture(r"d:\DAQ GARAPAN\Portoppolio\WEB Kelola Keuangan Keluarga dengan baitul Amanah.mp4")
fps = cap.get(cv2.CAP_PROP_FPS) or 24.0
cap.set(cv2.CAP_PROP_POS_FRAMES, int(8.4 * fps))
ok, frame = cap.read()
if ok:
    out = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9\daqdaily_src\portal_full.png"
    cv2.imwrite(out, frame)
    print("Saved:", out, frame.shape)
