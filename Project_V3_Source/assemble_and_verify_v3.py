import os
import subprocess
import cv2
import imageio_ffmpeg
import numpy as np

P = os.path.dirname(os.path.abspath(__file__))
SEG_NAMES = ["v3_seg1.mp4", "v3_seg2.mp4", "v3_seg3.mp4"]
AUDIO_WAV = os.path.join(P, "master_v3_audio.wav")
CONCAT_TXT = os.path.join(P, "concat_v3.txt")
FINAL_MP4 = r"d:\DAQ GARAPAN\Recap_DAQ_UKM_ASC_UM_2026_V3_16x9.mp4"
CHECK_JPG = os.path.join(P, "final_v3_check.jpg")


def main():
    for s in SEG_NAMES:
        sp = os.path.join(P, s)
        if not os.path.exists(sp) or os.path.getsize(sp) < 10000:
            raise RuntimeError(f"Missing/empty segment: {sp}")
    if not os.path.exists(AUDIO_WAV):
        raise RuntimeError(f"Missing audio: {AUDIO_WAV}")

    with open(CONCAT_TXT, "w", encoding="utf-8") as f:
        for s in SEG_NAMES:
            path_fwd = os.path.join(P, s).replace("\\", "/")
            f.write(f"file '{path_fwd}'\n")

    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [
        ffmpeg, "-y",
        "-f", "concat", "-safe", "0", "-i", CONCAT_TXT,
        "-i", AUDIO_WAV,
        "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2",
        "-movflags", "+faststart",
        "-shortest",
        FINAL_MP4,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"FFmpeg mux failed:\n{res.stderr[-2000:]}")

    print(f"Muxed OK: {FINAL_MP4} ({os.path.getsize(FINAL_MP4)} bytes)")

    probe = subprocess.run([ffmpeg, "-i", FINAL_MP4], capture_output=True, text=True)
    for line in probe.stderr.splitlines():
        if any(k in line for k in ("Duration:", "Stream #")):
            print("FFMPEG:", line.strip())

    cap = cv2.VideoCapture(FINAL_MP4)
    if not cap.isOpened():
        raise RuntimeError("cv2 failed to open FINAL_MP4")
    fps = cap.get(cv2.CAP_PROP_FPS)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    target_times = [2.75, 5.20, 11.0, 22.0, 34.00, 41.20, 46.50, 68.00, 68.40, 71.20, 78.50, 97.00]
    target_frames = {int(round(t * 30)): t for t in target_times}
    grabbed = {}
    decoded = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        if decoded in target_frames:
            im = cv2.resize(frame, (640, 360), interpolation=cv2.INTER_AREA)
            cv2.rectangle(im, (0, 0), (140, 26), (0, 0, 0), -1)
            cv2.putText(im, f"t={target_frames[decoded]:.2f}s", (8, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (80, 255, 160), 1)
            grabbed[decoded] = im
        decoded += 1
    cap.release()

    print(f"CV2 VERIFY: {w}x{h} @ {fps:.2f} fps, decoded_frames={decoded} ({decoded/fps:.2f}s)")

    tiles = [grabbed[fi] for fi in sorted(target_frames) if fi in grabbed]
    while len(tiles) % 4 != 0:
        tiles.append(np.zeros_like(tiles[0]))
    rows = [np.hstack(tiles[i : i + 4]) for i in range(0, len(tiles), 4)]
    cv2.imwrite(CHECK_JPG, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 90])
    print("Saved verification sheet:", CHECK_JPG)


if __name__ == "__main__":
    main()
