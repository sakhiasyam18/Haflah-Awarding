import argparse
import asyncio
import base64
import http.server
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

CHROME_EXE = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def load_static_map(asset_dir, html_path, frames_dir=None):
    cache = {}
    if asset_dir and os.path.isdir(asset_dir):
        for fn in os.listdir(asset_dir):
            full = os.path.join(asset_dir, fn)
            if os.path.isfile(full):
                with open(full, "rb") as f:
                    raw = f.read()
                    cache[f"/assets/{fn}"] = raw
                    cache[f"/master_assets/{fn}"] = raw
    if frames_dir and os.path.isdir(frames_dir):
        for fn in os.listdir(frames_dir):
            if fn.endswith(".jpg"):
                full = os.path.join(frames_dir, fn)
                with open(full, "rb") as f:
                    cache[f"/frames/{fn}"] = f.read()
    with open(html_path, "r", encoding="utf-8") as f:
        html_bytes = f.read().encode("utf-8")
    return cache, html_bytes


def start_server(cache, html_bytes):
    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            path = self.path.split("?")[0]
            if path in ("/", "/index.html"):
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(html_bytes)))
                self.end_headers()
                self.wfile.write(html_bytes)
                return
            data = cache.get(path)
            if data is not None:
                ext = os.path.splitext(path)[1].lower()
                mime = "application/javascript; charset=utf-8" if ext == ".js" else "image/png" if ext == ".png" else "image/jpeg" if ext in (".jpg", ".jpeg") else "application/octet-stream"
                self.send_response(200)
                self.send_header("Content-Type", mime)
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


async def cdp_call(ws, mid, method, params=None):
    payload = {"id": mid, "method": method}
    if params:
        payload["params"] = params
    await ws.send(json_dumps(payload))
    while True:
        raw = await ws.recv()
        msg = json_loads(raw)
        if msg.get("id") == mid:
            if "error" in msg:
                raise RuntimeError(f"CDP error on {method}: {msg['error']}")
            return msg.get("result", {})


import json
json_dumps = json.dumps
json_loads = json.loads


async def run_render(html_path, asset_dir, audio_wav, out_mp4, duration_s, preview_jpg=None, use_nvenc=True, frames_dir=None):
    cache, html_bytes = load_static_map(asset_dir, html_path, frames_dir=frames_dir)
    srv, port = start_server(cache, html_bytes)
    tmp_profile = tempfile.mkdtemp(prefix="daq169_")
    cdp_port = 9345

    proc = subprocess.Popen([
        CHROME_EXE,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--disable-dev-shm-usage",
        f"--remote-debugging-port={cdp_port}",
        f"--user-data-dir={tmp_profile}",
        "--window-size=1920,1080",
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
        raise RuntimeError("Could not connect Chrome CDP")

    try:
        async with websockets.connect(ws_url, max_size=60 * 1024 * 1024) as ws:
            mid = 1
            await cdp_call(ws, mid, "Emulation.setDeviceMetricsOverride", {
                "width": 1920, "height": 1080, "deviceScaleFactor": 1, "mobile": False
            }); mid += 1

            for _ in range(40):
                res = await cdp_call(ws, mid, "Runtime.evaluate", {
                    "expression": "document.readyState === 'complete' && typeof window.renderFrame === 'function'",
                    "returnByValue": True,
                }); mid += 1
                if res.get("result", {}).get("value"):
                    break
                await asyncio.sleep(0.2)

            await cdp_call(ws, mid, "Runtime.evaluate", {
                "expression": "document.fonts.ready",
                "awaitPromise": True,
            }); mid += 1

            # Wait for any custom preload routine (e.g. canvas video frame sequence)
            await cdp_call(ws, mid, "Runtime.evaluate", {
                "expression": "(typeof window.preloadAssets === 'function' ? window.preloadAssets() : Promise.resolve()).then(() => Promise.all(Array.from(document.images).map(i => i.decode().catch(()=>null))))",
                "awaitPromise": True,
            }); mid += 1

            if preview_jpg:
                # 12-tile (4x3) 16:9 contact sheet across 0..duration_s
                times = np.linspace(0.20, max(0.3, duration_s - 0.12), 12)
                tiles = []
                for t in times:
                    fidx = int(round(t * 30))
                    await cdp_call(ws, mid, "Runtime.evaluate", {
                        "expression": f"window.renderFrame({fidx}, {t:.4f})",
                        "awaitPromise": True,
                    }); mid += 1
                    shot = await cdp_call(ws, mid, "Page.captureScreenshot", {"format": "jpeg", "quality": 90}); mid += 1
                    arr = np.frombuffer(base64.b64decode(shot["data"]), dtype=np.uint8)
                    im = cv2.imdecode(arr, cv2.IMREAD_COLOR)
                    im = cv2.resize(im, (480, 270), interpolation=cv2.INTER_AREA)
                    cv2.rectangle(im, (0, 0), (140, 28), (15, 23, 42), -1)
                    cv2.putText(im, f"t={t:.2f}s", (8, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.56, (100, 255, 160), 2)
                    tiles.append(im)
                rows = [np.hstack(tiles[i:i + 4]) for i in range(0, 12, 4)]
                grid = np.vstack(rows)
                os.makedirs(os.path.dirname(preview_jpg), exist_ok=True)
                cv2.imwrite(preview_jpg, grid, [cv2.IMWRITE_JPEG_QUALITY, 92])
                print("Saved preview:", preview_jpg)
            else:
                fps = 30
                total_frames = int(round(duration_s * fps))
                os.makedirs(os.path.dirname(out_mp4), exist_ok=True)
                ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
                v_codec = [
                    "-vf", "format=yuv420p",
                    "-c:v", "h264_nvenc", "-preset", "p5", "-cq", "18",
                    "-pix_fmt", "yuv420p",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                ] if use_nvenc else [
                    "-vf", "format=yuv420p",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                    "-pix_fmt", "yuv420p",
                    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                ]
                cmd = [
                    ffmpeg, "-y",
                    "-f", "image2pipe",
                    "-vcodec", "mjpeg",
                    "-framerate", str(fps),
                    "-i", "-",
                    "-i", audio_wav,
                    *v_codec,
                    "-c:a", "aac",
                    "-b:a", "192k",
                    "-shortest",
                    "-movflags", "+faststart",
                    out_mp4,
                ]
                ff = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                t0 = time.time()
                for fidx in range(total_frames):
                    t = fidx / float(fps)
                    await cdp_call(ws, mid, "Runtime.evaluate", {
                        "expression": f"window.renderFrame({fidx}, {t:.6f})",
                        "awaitPromise": True,
                    }); mid += 1
                    shot = await cdp_call(ws, mid, "Page.captureScreenshot", {"format": "jpeg", "quality": 95}); mid += 1
                    ff.stdin.write(base64.b64decode(shot["data"]))
                    if (fidx + 1) % 60 == 0 or fidx + 1 == total_frames:
                        elap = time.time() - t0
                        print(f"Rendered {fidx+1}/{total_frames} ({(fidx+1)/elap:.1f} fps, {elap:.1f}s)", flush=True)
                ff.stdin.close()
                _, err_b = ff.communicate()
                if ff.returncode != 0:
                    raise RuntimeError(f"FFmpeg error ({ff.returncode}): {err_b.decode('utf-8', 'ignore')}")
                print("SUCCESS:", out_mp4, os.path.getsize(out_mp4), "bytes")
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
    ap.add_argument("--html", required=True)
    ap.add_argument("--assets", default="")
    ap.add_argument("--frames", default="")
    ap.add_argument("--audio", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--duration", type=float, default=6.5)
    ap.add_argument("--preview", default="")
    ap.add_argument("--cpu", action="store_true")
    args = ap.parse_args()
    asyncio.run(run_render(
        html_path=args.html,
        asset_dir=args.assets,
        audio_wav=args.audio,
        out_mp4=args.out,
        duration_s=args.duration,
        preview_jpg=args.preview or None,
        use_nvenc=not args.cpu,
        frames_dir=args.frames or None,
    ))
