import os
import subprocess
import imageio_ffmpeg
from audio_studio import build_master_soundtrack

OUT_DIR = r"d:\DAQ GARAPAN\Output_16x9"
SCRATCH = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9"
FINAL_MASTER = r"d:\DAQ GARAPAN\Recap_DAQ_UKM_ASC_UM_2026_16x9.mp4"

# Cohesive dramatic-arc playlist (Opening + 13 interleaved Web/App works + Closing CTA)
PLAYLIST = [
    ("00_Opening.mp4",       6.00),
    ("01_HARFI.mp4",         6.50),
    ("04_Ritun.mp4",         6.50),
    ("06_AlMumtazah.mp4",    6.50),
    ("11_KHATIN.mp4",        6.50),
    ("07_HIFZFLOW.mp4",      6.50),
    ("05_DZIKR.mp4",         6.50),
    ("02_DAQDaily.mp4",      6.50),
    ("10_FiqihPedia.mp4",    6.50),
    ("08_BaitulAmanah.mp4",  6.50),
    ("12_LearningQuran.mp4", 6.50),
    ("09_Atsar.mp4",         6.50),
    ("13_Rizcycle.mp4",      6.50),
    ("03_QalbuCare.mp4",     6.50),
    ("14_Closing_CTA.mp4",  10.00),
]

XFADE_DUR = 0.35
XFADE_TYPES = [
    "smoothleft", "fade", "smoothright", "fade",
    "smoothleft", "fade", "smoothright", "fade",
    "smoothleft", "fade", "smoothright", "fade",
    "fade", "fade",
]


def compile_master(use_nvenc=True):
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    # Compute exact start/end times for master audio sync
    timings = []
    cur_start = 0.0
    for idx, (fn, dur) in enumerate(PLAYLIST):
        path = os.path.join(OUT_DIR, fn)
        if not os.path.isfile(path):
            raise FileNotFoundError(f"Missing clip: {path}")
        timings.append((fn, cur_start, cur_start + dur))
        if idx < len(PLAYLIST) - 1:
            cur_start = cur_start + dur - XFADE_DUR

    total_dur = timings[-1][2]
    print(f"Master sequence: {len(PLAYLIST)} clips -> Total duration = {total_dur:.2f}s ({int(total_dur//60):02d}:{total_dur%60:05.2f})")

    master_wav = os.path.join(SCRATCH, "master_16x9_audio.wav")
    build_master_soundtrack(master_wav, timings)

    # Build FFmpeg filter_complex with normalized timestamps + uniform yuv420p/1920x1080/30fps + xfade
    inputs = []
    filter_parts = []
    for i, (fn, _) in enumerate(PLAYLIST):
        inputs.extend(["-i", os.path.join(OUT_DIR, fn)])
        filter_parts.append(f"[{i}:v]scale=1920:1080,format=yuv420p,settb=AVTB,setpts=PTS-STARTPTS,fps=30[v{i}];")

    inputs.extend(["-i", master_wav])
    aud_idx = len(PLAYLIST)

    prev = "v0"
    offset = PLAYLIST[0][1] - XFADE_DUR
    for i in range(1, len(PLAYLIST)):
        nxt = f"v{i}"
        raw_out = f"xf{i}_raw" if i < len(PLAYLIST) - 1 else "vout"
        tr = XFADE_TYPES[(i - 1) % len(XFADE_TYPES)]
        filter_parts.append(f"[{prev}][{nxt}]xfade=transition={tr}:duration={XFADE_DUR}:offset={offset:.3f}[{raw_out}];")
        if i < len(PLAYLIST) - 1:
            filter_parts.append(f"[{raw_out}]fps=30[xf{i}];")
            prev = f"xf{i}"
            offset += PLAYLIST[i][1] - XFADE_DUR
        else:
            prev = "vout"

    filter_complex = "".join(filter_parts).rstrip(";")

    vcodec = [
        "-c:v", "h264_nvenc", "-preset", "p5", "-cq", "18", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    ] if use_nvenc else [
        "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    ]

    cmd = [
        ffmpeg, "-y",
        *inputs,
        "-filter_complex", filter_complex,
        "-map", "[vout]",
        "-map", f"{aud_idx}:a",
        *vcodec,
        "-c:a", "aac", "-b:a", "192k",
        "-shortest",
        "-movflags", "+faststart",
        FINAL_MASTER,
    ]
    print("Running FFmpeg master xfade + NVENC mux...")
    res = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if res.returncode != 0:
        raise RuntimeError(res.stderr.decode("utf-8", "ignore")[-2000:])
    print("MASTER SUCCESS:", FINAL_MASTER, os.path.getsize(FINAL_MASTER), "bytes")


if __name__ == "__main__":
    compile_master(use_nvenc=True)
