import argparse
import asyncio
import base64
import http.server
import json
import os
import shutil
import socketserver
import subprocess
import tempfile
import threading
import time
import urllib.request

import cv2
import imageio_ffmpeg
import numpy as np
import websockets

SCRATCH = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch"
CLIPS_DIR = os.path.join(SCRATCH, "clips")
HTML_PATH = os.path.join(SCRATCH, "showreel.html")
AUDIO_PATH = os.path.join(SCRATCH, "master_audio.wav")
OUT_MP4 = r"d:\DAQ GARAPAN\Recap_Launching_DAQ_UKM_ASC_UM_2026.mp4"
CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def load_assets():
    with open(os.path.join(CLIPS_DIR, "meta.json"), "r", encoding="utf-8") as f:
        meta = json.load(f)
    cache = {}
    for clip in meta:
        cdir = os.path.join(CLIPS_DIR, clip)
        for fn in os.listdir(cdir):
            if fn.endswith(".jpg"):
                key = f"/clips/{clip}/{fn}"
                with open(os.path.join(cdir, fn), "rb") as fp:
                    cache[key] = fp.read()
    with open(HTML_PATH, "r", encoding="utf-8") as f:
        html_raw = f.read()
    return meta, cache, html_raw


def start_server(meta, cache, html_raw):
    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            path = self.path.split("?")[0]
            if path == "/" or path == "/index.html":
                port = self.server.server_address[1]
                body = (
                    html_raw
                    .replace("__CLIP_META__", json.dumps(meta))
                    .replace("__BASE_URL__", f"http://127.0.0.1:{port}")
                    .encode("utf-8")
                )
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)
                return
            data = cache.get(path)
            if data is not None:
                self.send_response(200)
                self.send_header("Content-Type", "image/jpeg")
                self.send_header("Cache-Control", "public, max-age=3600")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
            self.send_response(404)
            self.end_headers()

        def log_message(self, format, *args):
            pass

    class ThreadedHTTPServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
        daemon_threads = True

    srv = ThreadedHTTPServer(("127.0.0.1", 0), Handler)
    port = srv.server_address[1]
    t = threading.Thread(target=srv.serve_forever, daemon=True)
    t.start()
    return srv, port


async def cdp_call(ws, msg_id, method, params=None):
    payload = {"id": msg_id, "method": method}
    if params:
        payload["params"] = params
    await ws.send(json.dumps(payload))
    while True:
        raw = await ws.recv()
        msg = json.loads(raw)
        if msg.get("id") == msg_id:
            if "error" in msg:
                raise RuntimeError(f"CDP error on {method}: {msg['error']}")
            return msg.get("result", {})


async def render(preview=False):
    meta, cache, html_raw = load_assets()
    print(f"Loaded {len(cache)} clip frames into memory.")
    srv, port = start_server(meta, cache, html_raw)

    tmp_profile = tempfile.mkdtemp(prefix="daq_chrome_")
    cdp_port = 9335
    proc = subprocess.Popen([
        CHROME_EXE,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        f"--remote-debugging-port={cdp_port}",
        f"--user-data-dir={tmp_profile}",
        "--window-size=1080,1920",
        "--force-device-scale-factor=1",
        f"http://127.0.0.1:{port}/index.html",
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    ws_url = None
    for _ in range(40):
        try:
            pages = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{cdp_port}/json", timeout=1).read())
            for p in pages:
                if p.get("type") == "page":
                    ws_url = p["webSocketDebuggerUrl"]
                    break
            if ws_url:
                break
        except Exception:
            time.sleep(0.25)

    if not ws_url:
        proc.terminate()
        raise RuntimeError("Could not connect to Chrome CDP")

    try:
        async with websockets.connect(ws_url, max_size=50 * 1024 * 1024) as ws:
            mid = 1
            await cdp_call(ws, mid, "Emulation.setDeviceMetricsOverride", {
                "width": 1080, "height": 1920, "deviceScaleFactor": 1, "mobile": False
            }); mid += 1

            # Wait for page load + Google Fonts ready
            for _ in range(30):
                res = await cdp_call(ws, mid, "Runtime.evaluate", {
                    "expression": "document.readyState === 'complete' && typeof window.renderFrame === 'function'",
                    "returnByValue": True
                }); mid += 1
                if res.get("result", {}).get("value"):
                    break
                await asyncio.sleep(0.2)

            await cdp_call(ws, mid, "Runtime.evaluate", {
                "expression": "document.fonts.ready",
                "awaitPromise": True
            }); mid += 1

            if preview:
                times = [0.75, 2.15, 2.76, 3.5, 4.7, 6.2, 10.5, 16.0, 20.4, 22.8, 26.2, 28.4, 31.4, 34.0, 35.5, 37.5]
                tiles = []
                for idx, t in enumerate(times):
                    fidx = int(round(t * 30))
                    await cdp_call(ws, mid, "Runtime.evaluate", {
                        "expression": f"window.renderFrame({fidx}, {t:.4f})",
                        "awaitPromise": True
                    }); mid += 1
                    shot = await cdp_call(ws, mid, "Page.captureScreenshot", {"format": "jpeg", "quality": 90}); mid += 1
                    jpg = base64.b64decode(shot["data"])
                    arr = np.frombuffer(jpg, dtype=np.uint8)
                    im = cv2.imdecode(arr, cv2.IMREAD_COLOR)
                    im = cv2.resize(im, (270, 480))
                    cv2.rectangle(im, (0, 0), (145, 28), (0, 0, 0), -1)
                    cv2.putText(im, f"t={t:.2f}s", (8, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.58, (0, 255, 180), 2)
                    tiles.append(im)
                rows = [np.hstack(tiles[i:i+4]) for i in range(0, 16, 4)]
                grid = np.vstack(rows)
                out_preview = os.path.join(SCRATCH, "preview_grid.jpg")
                cv2.imwrite(out_preview, grid, [cv2.IMWRITE_JPEG_QUALITY, 92])
                print("Saved preview grid:", out_preview)
            else:
                fps = 30
                total_frames = int(38.0 * fps)
                ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
                cmd = [
                    ffmpeg, "-y",
                    "-f", "image2pipe",
                    "-vcodec", "mjpeg",
                    "-framerate", str(fps),
                    "-i", "-",
                    "-i", AUDIO_PATH,
                    "-c:v", "libx264",
                    "-preset", "medium",
                    "-crf", "18",
                    "-pix_fmt", "yuv420p",
                    "-c:a", "aac",
                    "-b:a", "192k",
                    "-shortest",
                    "-movflags", "+faststart",
                    OUT_MP4,
                ]
                ff = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                t_start = time.time()
                for fidx in range(total_frames):
                    t = fidx / float(fps)
                    await cdp_call(ws, mid, "Runtime.evaluate", {
                        "expression": f"window.renderFrame({fidx}, {t:.6f})",
                        "awaitPromise": True
                    }); mid += 1
                    shot = await cdp_call(ws, mid, "Page.captureScreenshot", {"format": "jpeg", "quality": 94}); mid += 1
                    jpg = base64.b64decode(shot["data"])
                    ff.stdin.write(jpg)
                    if (fidx + 1) % 150 == 0 or fidx + 1 == total_frames:
                        elapsed = time.time() - t_start
                        rate = (fidx + 1) / elapsed
                        print(f"Rendered {fidx+1}/{total_frames} frames ({rate:.1f} fps, elapsed {elapsed:.1f}s)", flush=True)

                ff.stdin.close()
                out_b, err_b = ff.communicate()
                if ff.returncode != 0:
                    raise RuntimeError(f"FFmpeg failed ({ff.returncode}): {err_b.decode('utf-8', 'ignore')}")
                print("SUCCESS! Wrote:", OUT_MP4, os.path.getsize(OUT_MP4))
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except Exception:
            proc.kill()
        srv.shutdown()
        shutil.rmtree(tmp_profile, ignore_errors=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true")
    args = ap.parse_args()
    asyncio.run(render(preview=args.preview))
