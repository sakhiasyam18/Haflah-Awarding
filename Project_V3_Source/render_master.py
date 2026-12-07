import argparse
import asyncio
import base64
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request

import cv2
import imageio_ffmpeg
import numpy as np
import websockets

P = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, P)
from render_16x9 import load_static_map, start_server, CHROME_EXE  # noqa: E402

FPS = 30


async def run(args):
    cache, html_bytes = load_static_map(args.assets, args.html)
    srv, sport = start_server(cache, html_bytes)
    prof = tempfile.mkdtemp(prefix="daqm_")
    proc = subprocess.Popen([
        CHROME_EXE, "--headless=new", "--disable-gpu", "--no-sandbox", "--disable-dev-shm-usage",
        f"--remote-debugging-port={args.port}", f"--user-data-dir={prof}",
        "--window-size=1920,1080", "--force-device-scale-factor=1",
        f"http://127.0.0.1:{sport}/index.html",
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    ws_url = None
    for _ in range(60):
        try:
            pages = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{args.port}/json", timeout=1).read())
            for pg in pages:
                if pg.get("type") == "page":
                    ws_url = pg["webSocketDebuggerUrl"]
                    break
            if ws_url:
                break
        except Exception:
            time.sleep(0.25)
    if not ws_url:
        proc.terminate()
        raise RuntimeError("no CDP")
    try:
        async with websockets.connect(ws_url, max_size=80 * 1024 * 1024) as ws:
            mid = 1

            async def call(m, params=None):
                nonlocal mid
                cid = mid
                mid += 1
                await ws.send(json.dumps({"id": cid, "method": m, "params": params or {}}))
                while True:
                    r = json.loads(await ws.recv())
                    if r.get("id") == cid:
                        if "error" in r:
                            raise RuntimeError(f"{m}: {r['error']}")
                        return r.get("result", {})

            await call("Emulation.setDeviceMetricsOverride", {"width": 1920, "height": 1080, "deviceScaleFactor": 1, "mobile": False})
            for _ in range(50):
                v = await call("Runtime.evaluate", {"expression": "document.readyState==='complete' && typeof window.renderFrame==='function'", "returnByValue": True})
                if v.get("result", {}).get("value"):
                    break
                await asyncio.sleep(0.2)
            await call("Runtime.evaluate", {"expression": "document.fonts.ready", "awaitPromise": True})
            await call("Runtime.evaluate", {"expression": "window.preloadAssets()", "awaitPromise": True})
            await asyncio.sleep(0.4)

            async def shot(t, q=94):
                fidx = int(round(t * FPS))
                r = await call("Runtime.evaluate", {"expression": f"window.renderFrame({fidx},{t:.5f})", "returnByValue": True})
                if "exceptionDetails" in r:
                    raise RuntimeError(json.dumps(r["exceptionDetails"])[:600])
                s = await call("Page.captureScreenshot", {"format": "jpeg", "quality": q})
                return base64.b64decode(s["data"])

            if args.preview:
                times = [float(x) for x in args.preview.split(",")]
                tiles = []
                t0 = time.time()
                for t in times:
                    jpg = await shot(t, 88)
                    im = cv2.imdecode(np.frombuffer(jpg, np.uint8), cv2.IMREAD_COLOR)
                    im = cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA)
                    cv2.rectangle(im, (0, 0), (110, 24), (0, 0, 0), -1)
                    cv2.putText(im, f"t={t:.2f}", (6, 17), cv2.FONT_HERSHEY_SIMPLEX, 0.52, (80, 255, 160), 1)
                    tiles.append(im)
                print(f"preview {len(times)} frames in {time.time()-t0:.1f}s")
                cols = args.cols
                while len(tiles) % cols:
                    tiles.append(np.zeros_like(tiles[0]))
                rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
                cv2.imwrite(args.out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 90])
                print("saved", args.out)
            else:
                ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
                vc = ["-c:v", "h264_nvenc", "-preset", "p5", "-cq", "17"] if not args.cpu else ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17"]
                cmd = [ffmpeg, "-y", "-f", "image2pipe", "-vcodec", "mjpeg", "-framerate", str(FPS), "-i", "-",
                       *vc, "-vf", "format=yuv420p", "-pix_fmt", "yuv420p",
                       "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                       "-an", args.out]
                ff = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                t0 = time.time()
                total = args.end - args.start
                for n, fi in enumerate(range(args.start, args.end)):
                    jpg = await shot(fi / FPS)
                    ff.stdin.write(jpg)
                    if (n + 1) % 100 == 0 or n + 1 == total:
                        print(f"[seg {args.start}-{args.end}] {n+1}/{total} ({(n+1)/(time.time()-t0):.1f} fps)", flush=True)
                ff.stdin.close()
                _, err = ff.communicate()
                if ff.returncode != 0:
                    raise RuntimeError(err.decode("utf-8", "ignore")[-1500:])
                print("SEG OK", args.out, os.path.getsize(args.out))
    finally:
        proc.terminate()
        srv.shutdown()
        shutil.rmtree(prof, ignore_errors=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", default=os.path.join(P, "master_v3.html"))
    ap.add_argument("--assets", default=os.path.join(P, "master_assets"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--port", type=int, default=9370)
    ap.add_argument("--preview", default="")
    ap.add_argument("--cols", type=int, default=4)
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--end", type=int, default=2850)
    ap.add_argument("--cpu", action="store_true")
    asyncio.run(run(ap.parse_args()))
