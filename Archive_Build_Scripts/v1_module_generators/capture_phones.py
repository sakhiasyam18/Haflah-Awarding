import asyncio
import base64
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request

import websockets
from PIL import Image

P = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9"
sys.path.insert(0, P)
from render_16x9 import load_static_map, start_server, CHROME_EXE  # noqa: E402

OUT = os.path.join(P, "master_assets")
TASKS = [
    ("ritun_show.html", 99, 3.3, "document.getElementById('phoneWrap').style.transform='none';", ".phone-screen", "phone_ritun.jpg"),
    ("dzikr_show.html", 87, 2.9, "document.getElementById('isoPhone').style.transform='none';", ".iso-screen", "phone_dzikr.jpg"),
]


async def run_task(html, fidx, t, js, sel, out_name, port):
    cache, html_bytes = load_static_map("", os.path.join(P, html))
    srv, sport = start_server(cache, html_bytes)
    prof = tempfile.mkdtemp(prefix="capph_")
    proc = subprocess.Popen([CHROME_EXE, "--headless=new", "--disable-gpu", "--no-sandbox",
                             f"--remote-debugging-port={port}", f"--user-data-dir={prof}",
                             "--window-size=1920,1080", "--force-device-scale-factor=1",
                             f"http://127.0.0.1:{sport}/index.html"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        ws_url = None
        for _ in range(40):
            try:
                pages = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{port}/json", timeout=1).read())
                for pg in pages:
                    if pg.get("type") == "page":
                        ws_url = pg["webSocketDebuggerUrl"]
                        break
                if ws_url:
                    break
            except Exception:
                time.sleep(0.25)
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
                        return r.get("result", {})

            await call("Emulation.setDeviceMetricsOverride", {"width": 1920, "height": 1080, "deviceScaleFactor": 1, "mobile": False})
            await asyncio.sleep(1.5)
            await call("Runtime.evaluate", {"expression": "document.fonts.ready", "awaitPromise": True})
            await call("Runtime.evaluate", {"expression": f"window.renderFrame({fidx},{t})", "awaitPromise": True})
            await call("Runtime.evaluate", {"expression": js})
            await asyncio.sleep(0.3)
            r = await call("Runtime.evaluate", {"expression": f"JSON.stringify(document.querySelector('{sel}').getBoundingClientRect())", "returnByValue": True})
            rc = json.loads(r["result"]["value"])
            ins = 8
            clip = {"x": rc["x"] + ins, "y": rc["y"] + ins, "width": rc["width"] - 2 * ins, "height": rc["height"] - 2 * ins, "scale": 2}
            shot = await call("Page.captureScreenshot", {"format": "png", "clip": clip})
            im = Image.open(io.BytesIO(base64.b64decode(shot["data"]))).convert("RGB")
            im.save(os.path.join(OUT, out_name), quality=93)
            print("saved", out_name, im.size)
    finally:
        proc.terminate()
        srv.shutdown()
        shutil.rmtree(prof, ignore_errors=True)


async def main():
    for i, task in enumerate(TASKS):
        await run_task(*task, port=9360 + i)


asyncio.run(main())
