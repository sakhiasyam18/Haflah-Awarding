import asyncio, base64, json, os, sys, time, tempfile, subprocess, urllib.request
import cv2
import numpy as np
import websockets

sys.path.insert(0, r"d:\DAQ GARAPAN\Project_V3_Source")
from render_16x9 import load_static_map, start_server, cdp_call, CHROME_EXE

HTML_PATH = r"d:\DAQ GARAPAN\Project_V3_Source\master_v4.html"
ASSET_DIR = r"d:\DAQ GARAPAN\Project_V3_Source\master_assets"
OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_preview_tmp")
os.makedirs(OUT_DIR, exist_ok=True)

async def test_cdp_frames():
    cache, html_bytes = load_static_map(ASSET_DIR, HTML_PATH)
    srv, port = start_server(cache, html_bytes)
    tmp_prof = tempfile.mkdtemp(prefix="chk_cdp_")
    proc = subprocess.Popen([
        CHROME_EXE, "--headless=new", "--disable-gpu", "--no-sandbox", "--disable-dev-shm-usage",
        "--remote-debugging-port=9351", f"--user-data-dir={tmp_prof}",
        "--window-size=1920,1080", "--force-device-scale-factor=1",
        f"http://127.0.0.1:{port}/index.html"
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    ws_url = None
    for _ in range(40):
        try:
            pages = json.loads(urllib.request.urlopen("http://127.0.0.1:9351/json", timeout=1).read())
            for p in pages:
                if p.get("type") == "page":
                    ws_url = p["webSocketDebuggerUrl"]; break
            if ws_url: break
        except Exception:
            time.sleep(0.2)

    if not ws_url:
        proc.terminate()
        raise RuntimeError("No CDP ws_url for HTTP mode")

    try:
        async with websockets.connect(ws_url, max_size=60 * 1024 * 1024) as ws:
            mid = 1
            await cdp_call(ws, mid, "Runtime.enable", {}); mid += 1
            await cdp_call(ws, mid, "Emulation.setDeviceMetricsOverride", {
                "width": 1920, "height": 1080, "deviceScaleFactor": 1, "mobile": False
            }); mid += 1
            for _ in range(40):
                r = await cdp_call(ws, mid, "Runtime.evaluate", {
                    "expression": "document.readyState==='complete' && typeof window.renderFrame==='function'",
                    "returnByValue": True
                }); mid += 1
                if r.get("result", {}).get("value"): break
                await asyncio.sleep(0.2)
            await cdp_call(ws, mid, "Runtime.evaluate", {"expression": "document.fonts.ready", "awaitPromise": True}); mid += 1
            await cdp_call(ws, mid, "Runtime.evaluate", {"expression": "window.preloadAssets()", "awaitPromise": True}); mid += 1

            st = await cdp_call(ws, mid, "Runtime.evaluate", {
                "expression": "JSON.stringify({ready: MB3D.ready, failed: MB3D.failed, hasThree: typeof THREE!=='undefined', b64Len: (window.MACBOOK_GLB_B64||'').length})",
                "returnByValue": True
            }); mid += 1
            print("HTTP MB3D STATE:", st.get("result", {}).get("value"))

            times = [11.25, 12.20, 13.35, 14.20, 84.35, 85.30, 86.60, 87.60, 88.65, 89.60, 3.80, 96.00]
            tiles = []
            for t in times:
                fidx = int(round(t * 30))
                await cdp_call(ws, mid, "Runtime.evaluate", {
                    "expression": f"window.renderFrame({fidx}, {t:.4f})", "awaitPromise": True
                }); mid += 1
                shot = await cdp_call(ws, mid, "Page.captureScreenshot", {"format": "jpeg", "quality": 92}); mid += 1
                im = cv2.imdecode(np.frombuffer(base64.b64decode(shot["data"]), dtype=np.uint8), cv2.IMREAD_COLOR)
                if abs(t - 13.35) < 0.05:
                    cv2.imwrite(os.path.join(OUT_DIR, "s3a_closeup.jpg"), im, [cv2.IMWRITE_JPEG_QUALITY, 94])
                if abs(t - 87.60) < 0.05:
                    cv2.imwrite(os.path.join(OUT_DIR, "s5b_closeup.jpg"), im, [cv2.IMWRITE_JPEG_QUALITY, 94])
                sm = cv2.resize(im, (480, 270), interpolation=cv2.INTER_AREA)
                cv2.rectangle(sm, (0, 0), (150, 28), (15, 23, 42), -1)
                cv2.putText(sm, f"t={t:.2f}s", (8, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.56, (100, 255, 160), 2)
                tiles.append(sm)
            grid = np.vstack([np.hstack(tiles[i:i+4]) for i in range(0, 12, 4)])
            out_prev = os.path.join(OUT_DIR, "v4_glb_preview.jpg")
            cv2.imwrite(out_prev, grid, [cv2.IMWRITE_JPEG_QUALITY, 93])
            print("Saved:", out_prev)
    finally:
        proc.terminate()
        srv.shutdown()

async def test_file_manual():
    file_url = "file:///d:/DAQ%20GARAPAN/Project_V3_Source/master_v4.html"
    tmp_prof = tempfile.mkdtemp(prefix="chk_file_")
    proc = subprocess.Popen([
        CHROME_EXE, "--headless=new", "--disable-gpu", "--no-sandbox", "--disable-dev-shm-usage",
        "--remote-debugging-port=9352", f"--user-data-dir={tmp_prof}",
        "--window-size=1366,768", "--force-device-scale-factor=1",
        file_url
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    ws_url = None
    for _ in range(40):
        try:
            pages = json.loads(urllib.request.urlopen("http://127.0.0.1:9352/json", timeout=1).read())
            for p in pages:
                if p.get("type") == "page":
                    ws_url = p["webSocketDebuggerUrl"]; break
            if ws_url: break
        except Exception:
            time.sleep(0.2)

    if not ws_url:
        proc.terminate()
        raise RuntimeError("No CDP ws_url for file:/// mode")

    try:
        async with websockets.connect(ws_url, max_size=60 * 1024 * 1024) as ws:
            mid = 1
            await cdp_call(ws, mid, "Runtime.enable", {}); mid += 1
            await cdp_call(ws, mid, "Emulation.setDeviceMetricsOverride", {
                "width": 1366, "height": 768, "deviceScaleFactor": 1, "mobile": False
            }); mid += 1
            for _ in range(40):
                r = await cdp_call(ws, mid, "Runtime.evaluate", {
                    "expression": "document.readyState==='complete' && window.MB3D && (MB3D.ready || MB3D.failed)",
                    "returnByValue": True
                }); mid += 1
                if r.get("result", {}).get("value"): break
                await asyncio.sleep(0.2)

            res = await cdp_call(ws, mid, "Runtime.evaluate", {
                "expression": """(async () => {
                  if (window.__mbReady) await window.__mbReady();
                  const broken = Array.from(document.images).filter(i => !i.complete || i.naturalWidth===0).map(i=>i.src);
                  // Pause playback, click S3a Laptop & S5b Laptop End buttons
                  const playBtn = document.getElementById('mhPlay');
                  if (playBtn && playBtn.textContent==='Pause') playBtn.click();
                  const btns = Array.from(document.querySelectorAll('#mhJumps button'));
                  const b3a = btns.find(b=>b.textContent.includes('S3a'));
                  const b5b = btns.find(b=>b.textContent.includes('S5b'));
                  return JSON.stringify({ready: MB3D.ready, failed: MB3D.failed, totalImgs: document.images.length, brokenCount: broken.length, has3aBtn: !!b3a, has5bBtn: !!b5b});
                })()""",
                "awaitPromise": True, "returnByValue": True
            }); mid += 1
            print("FILE:/// MANUAL STATE:", res.get("result", {}).get("value"))

            # Capture S3a click and S5b click side-by-side
            shots = []
            for label in ["S3a", "S5b"]:
                await cdp_call(ws, mid, "Runtime.evaluate", {
                    "expression": f"Array.from(document.querySelectorAll('#mhJumps button')).find(b=>b.textContent.includes('{label}')).click()",
                    "returnByValue": True
                }); mid += 1
                await asyncio.sleep(0.15)
                sh = await cdp_call(ws, mid, "Page.captureScreenshot", {"format": "jpeg", "quality": 92}); mid += 1
                im = cv2.imdecode(np.frombuffer(base64.b64decode(sh["data"]), dtype=np.uint8), cv2.IMREAD_COLOR)
                shots.append(im)
            combined = np.hstack(shots)
            out_man = os.path.join(OUT_DIR, "v4_glb_manual.jpg")
            cv2.imwrite(out_man, combined, [cv2.IMWRITE_JPEG_QUALITY, 93])
            print("Saved manual check:", out_man)
    finally:
        proc.terminate()

async def main():
    await test_cdp_frames()
    await test_file_manual()

if __name__ == "__main__":
    asyncio.run(main())
