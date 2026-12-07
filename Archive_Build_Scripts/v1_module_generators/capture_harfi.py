import asyncio
import base64
import json
import os
import shutil
import subprocess
import tempfile
import time
import urllib.request
import websockets

OUT = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\harfi_src"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
URL = "https://arabic-learning-website-7de09f.netlify.app/"


async def main():
    os.makedirs(OUT, exist_ok=True)
    prof = tempfile.mkdtemp(prefix="harfi_cap_")
    port = 9341
    proc = subprocess.Popen([
        CHROME,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        f"--remote-debugging-port={port}",
        f"--user-data-dir={prof}",
        "--window-size=1440,900",
        URL,
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    try:
        ws_url = None
        for _ in range(40):
            try:
                pages = json.loads(urllib.request.urlopen(f"http://127.0.0.1:{port}/json", timeout=1).read())
                for p in pages:
                    if p.get("type") == "page":
                        ws_url = p["webSocketDebuggerUrl"]
                        break
                if ws_url:
                    break
            except Exception:
                time.sleep(0.25)

        if not ws_url:
            raise RuntimeError("No Chrome CDP URL")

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

            await asyncio.sleep(2.5)
            await call("Runtime.evaluate", {"expression": "document.fonts.ready", "awaitPromise": True})
            h = (await call("Runtime.evaluate", {"expression": "document.documentElement.scrollHeight", "returnByValue": True}))["result"]["value"]
            await call("Emulation.setDeviceMetricsOverride", {
                "width": 1440,
                "height": int(h),
                "deviceScaleFactor": 2,
                "mobile": False,
            })
            await asyncio.sleep(0.6)
            imgs = (await call("Runtime.evaluate", {
                "expression": "Array.from(document.querySelectorAll('img')).map(e => ({alt:e.alt||'', src:e.src||'', r:e.getBoundingClientRect().toJSON()}))",
                "returnByValue": True
            }))["result"]["value"]

            shot = await call("Page.captureScreenshot", {"format": "png"})
            full_path = os.path.join(OUT, "harfi_full_2x.png")
            with open(full_path, "wb") as f:
                f.write(base64.b64decode(shot["data"]))

            # Also capture normal 1440x900 above-the-fold desktop hero view at 2x
            await call("Emulation.setDeviceMetricsOverride", {
                "width": 1440,
                "height": 900,
                "deviceScaleFactor": 2,
                "mobile": False,
            })
            await asyncio.sleep(0.3)
            shot_hero = await call("Page.captureScreenshot", {"format": "png"})
            hero_path = os.path.join(OUT, "harfi_hero_2x.png")
            with open(hero_path, "wb") as f:
                f.write(base64.b64decode(shot_hero["data"]))

            with open(os.path.join(OUT, "dom_info.json"), "w", encoding="utf-8") as f:
                json.dump({"height": h, "imgs": imgs}, f, indent=2)
            print("Captured full height:", h, "imgs:", len(imgs))
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except Exception:
            proc.kill()
        shutil.rmtree(prof, ignore_errors=True)


if __name__ == "__main__":
    asyncio.run(main())
