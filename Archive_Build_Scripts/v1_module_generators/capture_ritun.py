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

OUT = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\ritun_src"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
URL = "https://sakhiasyam18.github.io/DAQ-NIE-2026/"


async def main():
    os.makedirs(OUT, exist_ok=True)
    prof = tempfile.mkdtemp(prefix="ritun_cap_")
    port = 9351
    proc = subprocess.Popen([
        CHROME, "--headless=new", "--disable-gpu", "--no-sandbox",
        f"--remote-debugging-port={port}", f"--user-data-dir={prof}",
        "--window-size=1440,900", URL,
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
            info = (await call("Runtime.evaluate", {
                "expression": "JSON.stringify({title:document.title, h:document.documentElement.scrollHeight, text:document.body.innerText.slice(0,1200)})",
                "returnByValue": True,
            }))["result"]["value"]
            with open(os.path.join(OUT, "info.json"), "w", encoding="utf-8") as f:
                f.write(info)

            # Desktop view
            await call("Emulation.setDeviceMetricsOverride", {"width": 1440, "height": 900, "deviceScaleFactor": 2, "mobile": False})
            await asyncio.sleep(0.4)
            shot1 = await call("Page.captureScreenshot", {"format": "png"})
            with open(os.path.join(OUT, "ritun_desktop.png"), "wb") as f:
                f.write(base64.b64decode(shot1["data"]))

            # Mobile view (390x844 @ 2x)
            await call("Emulation.setDeviceMetricsOverride", {"width": 390, "height": 844, "deviceScaleFactor": 2, "mobile": True})
            await asyncio.sleep(0.4)
            shot2 = await call("Page.captureScreenshot", {"format": "png"})
            with open(os.path.join(OUT, "ritun_mobile.png"), "wb") as f:
                f.write(base64.b64decode(shot2["data"]))
            print("Captured Ritun mockup:", info[:240])
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except Exception:
            proc.kill()
        shutil.rmtree(prof, ignore_errors=True)


if __name__ == "__main__":
    asyncio.run(main())
