import json
import os

OUT_DIR = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9"

SHARED_FRAME_LOADER = """
const TOTAL_FRAMES = 195;
const VID_FRAMES = new Array(TOTAL_FRAMES);
window.preloadAssets = async function() {
  const chunk = 24;
  for (let i = 0; i < TOTAL_FRAMES; i += chunk) {
    const batch = [];
    for (let j = i; j < Math.min(TOTAL_FRAMES, i + chunk); j++) {
      batch.push(new Promise((res) => {
        const im = new Image();
        im.onload = () => { VID_FRAMES[j] = im; res(); };
        im.onerror = () => res();
        im.src = `/frames/f_${String(j).padStart(4, '0')}.jpg`;
      }));
    }
    await Promise.all(batch);
  }
};
function drawVidFrame(canvasId, fidx) {
  const cv = document.getElementById(canvasId);
  if (!cv) return;
  const ctx = cv.getContext('2d');
  const idx = Math.max(0, Math.min(TOTAL_FRAMES - 1, fidx));
  const im = VID_FRAMES[idx] || VID_FRAMES.find(Boolean);
  if (im) ctx.drawImage(im, 0, 0, cv.width, cv.height);
}
"""

EASING_JS = """
const DUR = 6.50;
function clamp(x, a = 0, b = 1) { return Math.max(a, Math.min(b, x)); }
function prog(t, t0, t1) { return clamp((t - t0) / Math.max(1e-6, t1 - t0)); }
function easeOutCubic(x) { return 1 - Math.pow(1 - clamp(x), 3); }
function easeInOutCubic(x) {
  x = clamp(x);
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
}
function easeOutBack(x) {
  x = clamp(x);
  const c1 = 1.70158, c3 = c1 + 1;
  return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
}
const el = id => document.getElementById(id);
"""


def write_06_almumtazah():
    # Gaya A1: Floating Silver Laptop Cinema Frame (Emerald + Gold) + 4 Bento Badges on Right
    html = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8" />
<title>Al Mumtazah — 16:9 Showcase</title>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #F5FBF6; font-family: 'Plus Jakarta Sans', system-ui, sans-serif; color: #0F2419; }}
  .stage {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; background: linear-gradient(135deg, #F5FBF6 0%, #EAF7EC 52%, #FFF9EB 100%); }}
  .blob {{ position: absolute; border-radius: 50%; filter: blur(95px); pointer-events: none; }}
  .b1 {{ width: 780px; height: 780px; background: rgba(16, 185, 129, 0.22); top: -200px; right: -120px; }}
  .b2 {{ width: 660px; height: 660px; background: rgba(245, 158, 11, 0.18); bottom: -200px; left: -120px; }}

  .topbar {{ position: absolute; top: 38px; left: 88px; right: 88px; height: 44px; display: flex; align-items: center; justify-content: space-between; z-index: 40; }}
  .tb-pill {{ display: inline-flex; align-items: center; gap: 10px; padding: 8px 18px; border-radius: 999px; background: rgba(255,255,255,0.9); border: 1.5px solid rgba(5,150,105,0.20); font-size: 14px; font-weight: 800; color: #065F46; letter-spacing: 0.04em; text-transform: uppercase; }}
  .tb-dot {{ width: 9px; height: 9px; border-radius: 50%; background: #10B981; }}
  .tb-right {{ display: flex; align-items: center; gap: 16px; font-size: 15px; font-weight: 700; color: #475569; }}
  .progress-track {{ width: 145px; height: 7px; border-radius: 999px; background: rgba(6,95,70,0.12); overflow: hidden; }}
  .progress-fill {{ height: 100%; width: 0%; border-radius: 999px; background: linear-gradient(90deg, #059669, #D97706); }}

  /* Header Bar */
  .head-strip {{ position: absolute; top: 104px; left: 88px; right: 88px; display: flex; align-items: flex-end; justify-content: space-between; z-index: 30; }}
  .brand-h {{ font-size: 54px; font-weight: 800; letter-spacing: -0.03em; color: #064E3B; line-height: 1; }}
  .brand-tag {{ font-size: 22px; font-weight: 600; color: #047857; margin-top: 8px; }}
  .author-pill {{ padding: 12px 22px; border-radius: 18px; background: rgba(255,255,255,0.92); border: 1.5px solid #A7F3D0; box-shadow: 0 10px 24px rgba(6,78,59,0.06); font-size: 16px; font-weight: 800; color: #065F46; }}

  /* Laptop Cinema Frame */
  .workspace {{ position: absolute; top: 230px; left: 88px; right: 88px; bottom: 64px; display: flex; align-items: center; gap: 46px; z-index: 25; perspective: 1800px; }}
  .laptop-frame {{
    width: 1120px; height: 615px; flex-shrink: 0;
    background: #1E293B; border-radius: 26px; padding: 16px 16px 26px 16px;
    box-shadow: 0 38px 82px rgba(6, 78, 59, 0.22), 0 0 0 2px rgba(255,255,255,0.45);
    display: flex; flex-direction: column;
  }}
  .cam-dot {{ width: 9px; height: 9px; border-radius: 50%; background: #475569; margin: 0 auto 10px; }}
  .screen-wrap {{ flex: 1; border-radius: 14px; overflow: hidden; background: #fff; position: relative; }}
  .screen-wrap canvas {{ width: 100%; height: 100%; display: block; object-fit: cover; }}
  .laptop-lip {{ position: absolute; bottom: -14px; left: -30px; right: -30px; height: 18px; border-radius: 0 0 18px 18px; background: linear-gradient(180deg, #CBD5E1, #94A3B8); }}

  /* Right Telemetry Stack */
  .feat-col {{ flex: 1; display: flex; flex-direction: column; gap: 18px; }}
  .feat-card {{
    background: rgba(255,255,255,0.94); border: 1.5px solid #D1FAE5; border-radius: 22px;
    padding: 20px 24px; box-shadow: 0 16px 34px rgba(6,78,59,0.07);
    display: flex; align-items: center; gap: 16px;
  }}
  .f-ico {{ width: 52px; height: 52px; border-radius: 15px; background: linear-gradient(135deg, #059669, #10B981); color: #fff; font-size: 24px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }}
  .f-t {{ font-size: 19px; font-weight: 800; color: #064E3B; }}
  .f-s {{ font-size: 14px; font-weight: 600; color: #64748B; margin-top: 2px; }}

  .lockup {{ position: absolute; inset: 0; z-index: 60; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; background: radial-gradient(circle, rgba(245,251,246,0.97), rgba(234,247,236,0.99)); pointer-events: none; }}
  .cl-b {{ padding: 10px 22px; border-radius: 999px; background: #D1FAE5; color: #065F46; font-size: 16px; font-weight: 800; margin-bottom: 20px; }}
  .cl-t {{ font-size: 76px; font-weight: 800; letter-spacing: -0.04em; color: #064E3B; margin-bottom: 14px; }}
  .cl-tg {{ font-size: 28px; font-weight: 700; color: #D97706; margin-bottom: 14px; max-width: 900px; }}
  .cl-cr {{ font-size: 20px; font-weight: 600; color: #475569; }}
  .curtain {{ position: absolute; inset: 0; background: #F5FBF6; z-index: 80; pointer-events: none; }}
</style></head>
<body>
<div class="stage">
  <div class="blob b1"></div><div class="blob b2"></div>
  <div class="topbar" id="topbar">
    <div class="tb-pill"><span class="tb-dot"></span> UKM ASC DAQ 2026 · WEB EDUKASI AL-QUR'AN</div>
    <div class="tb-right"><span>06 / 13 · Al Mumtazah</span><div class="progress-track"><div class="progress-fill" id="topProgress"></div></div></div>
  </div>
  <div class="head-strip" id="headStrip">
    <div>
      <div class="brand-h">Al Mumtazah</div>
      <div class="brand-tag">Teman Perjalanan Al-Qur'an — Baca, Dengar &amp; Pelajari lewat Misi Harian</div>
    </div>
    <div class="author-pill">👤 M. Risky Hermawan · Web PWA</div>
  </div>
  <div class="workspace" id="workspace">
    <div class="laptop-frame" id="laptopFrame">
      <div class="cam-dot"></div>
      <div class="screen-wrap"><canvas id="vidCv" width="1200" height="580"></canvas></div>
      <div class="laptop-lip"></div>
    </div>
    <div class="feat-col">
      <div class="feat-card" id="fc1"><div class="f-ico">📖</div><div><div class="f-t">114 Surah &amp; 7 Menu Utama</div><div class="f-s">Beranda, Al-Qur'an, Sholat, Belajar, Perjalanan, Dzikir</div></div></div>
      <div class="feat-card" id="fc2"><div class="f-ico">🗣️</div><div><div class="f-t">17 Titik Makhraj &amp; 8 Bab Tajwid</div><div class="f-s">Dilengkapi kuis interaktif penguji pemahaman</div></div></div>
      <div class="feat-card" id="fc3"><div class="f-ico">🌱</div><div><div class="f-t">Sistem XP &amp; Qur'an Garden</div><div class="f-s">Misi harian membangun taman virtual Qur'an</div></div></div>
      <div class="feat-card" id="fc4"><div class="f-ico">⚡</div><div><div class="f-t">Mode Offline / PWA Ready</div><div class="f-s">Tetap nyaman diakses kapan saja tanpa kendala</div></div></div>
    </div>
  </div>
  <div class="lockup" id="lockup">
    <div class="cl-b">06 / 13 · UKM ASC DAQ 2026</div>
    <div class="cl-t">Al Mumtazah</div>
    <div class="cl-tg">Website Membaca, Mendengar &amp; Mempelajari Al-Qur'an lewat Misi Harian &amp; Taman Virtual</div>
    <div class="cl-cr">Karya <b>M. Risky Hermawan</b></div>
  </div>
  <div class="curtain" id="curtain"></div>
</div>
<script>
{SHARED_FRAME_LOADER}
{EASING_JS}
window.renderFrame = function(fidx, t) {{
  drawVidFrame('vidCv', fidx);
  let cOp = 0;
  if (t < 0.24) cOp = 1 - easeOutCubic(t / 0.24);
  else if (t > 6.26) cOp = easeInOutCubic((t - 6.26) / 0.24);
  el('curtain').style.opacity = cOp.toFixed(4);
  el('topProgress').style.width = `${{(clamp(t/DUR)*100).toFixed(2)}}%`;

  const wLock = easeInOutCubic(prog(t, 5.56, 5.88));
  const lpIn = easeOutCubic(prog(t, 0.05, 0.55));
  el('topbar').style.opacity = (easeOutCubic(prog(t,0.02,0.3)) * (1 - wLock)).toFixed(4);
  el('headStrip').style.opacity = (easeOutCubic(prog(t,0.12,0.48)) * (1 - wLock)).toFixed(4);
  el('workspace').style.opacity = (1 - wLock).toFixed(4);
  el('laptopFrame').style.transform = `translateY(${{((1-lpIn)*36).toFixed(1)}}px) rotateY(${{((1-lpIn)*-12 + Math.sin(t*1.2)*2.2).toFixed(2)}}deg) scale(${{(0.94 + 0.06*lpIn).toFixed(4)}})`;

  [0.75, 1.35, 1.95, 2.55].forEach((ft, i) => {{
    const p = easeOutBack(prog(t, ft, ft + 0.34));
    const card = el('fc' + (i + 1));
    card.style.opacity = clamp(prog(t, ft, ft + 0.16)).toFixed(3);
    card.style.transform = `translateX(${{((1-p)*48).toFixed(1)}}px) scale(${{(0.93+0.07*p).toFixed(4)}})`;
  }});

  el('lockup').style.opacity = wLock.toFixed(4);
  el('lockup').style.transform = `scale(${{(0.94 + 0.06*easeOutCubic(prog(t,5.56,5.96))).toFixed(4)}})`;
}};
</script></body></html>"""
    with open(os.path.join(OUT_DIR, "06_almumtazah_show.html"), "w", encoding="utf-8") as f:
        f.write(html)


def write_07_hifzflow():
    # Gaya A2: Centered Wide Cinema Frame + Top 5-Step Qur'an Today Bar + Bottom Telemetry Strip (Cool Indigo-Cyan Studio!)
    html = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8" />
<title>HIFZFLOW — 16:9 Showcase</title>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #F3F6FE; font-family: 'Plus Jakarta Sans', system-ui, sans-serif; color: #0F172A; }}
  .stage {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; background: linear-gradient(135deg, #F3F6FE 0%, #EEF2FF 48%, #ECFEFF 100%); }}
  .blob {{ position: absolute; border-radius: 50%; filter: blur(95px); pointer-events: none; }}
  .b1 {{ width: 780px; height: 780px; background: rgba(99, 102, 241, 0.20); top: -220px; left: -100px; }}
  .b2 {{ width: 680px; height: 680px; background: rgba(20, 184, 166, 0.18); bottom: -200px; right: -100px; }}

  .topbar {{ position: absolute; top: 34px; left: 88px; right: 88px; height: 42px; display: flex; align-items: center; justify-content: space-between; z-index: 40; }}
  .tb-pill {{ display: inline-flex; align-items: center; gap: 10px; padding: 8px 18px; border-radius: 999px; background: rgba(255,255,255,0.9); border: 1.5px solid rgba(79,70,229,0.20); font-size: 14px; font-weight: 800; color: #3730A3; text-transform: uppercase; letter-spacing: 0.04em; }}
  .tb-dot {{ width: 9px; height: 9px; border-radius: 50%; background: #4F46E5; }}
  .tb-right {{ display: flex; align-items: center; gap: 16px; font-size: 15px; font-weight: 700; color: #475569; }}
  .progress-track {{ width: 145px; height: 7px; border-radius: 999px; background: rgba(79,70,229,0.12); overflow: hidden; }}
  .progress-fill {{ height: 100%; width: 0%; border-radius: 999px; background: linear-gradient(90deg, #4F46E5, #0D9488); }}

  /* Centered 5-Step Flow Bar above Browser */
  .top-center {{ position: absolute; top: 90px; left: 88px; right: 88px; display: flex; align-items: center; justify-content: space-between; z-index: 30; }}
  .hf-title {{ font-size: 46px; font-weight: 800; letter-spacing: -0.03em; color: #1E1B4B; }}
  .hf-sub {{ font-size: 18px; font-weight: 600; color: #4338CA; }}
  .steps-pills {{ display: flex; gap: 10px; }}
  .sp {{ padding: 9px 16px; border-radius: 999px; background: rgba(255,255,255,0.9); border: 1.5px solid #C7D2FE; font-size: 14px; font-weight: 800; color: #4338CA; }}
  .sp.lit {{ background: #4F46E5; color: #FFFFFF; border-color: #4F46E5; box-shadow: 0 8px 18px rgba(79,70,229,0.28); }}

  /* Centered Cinema Canvas */
  .center-browser {{
    position: absolute; top: 186px; left: 50%; width: 1320px; height: 676px; margin-left: -660px;
    background: #FFFFFF; border-radius: 26px; border: 1.5px solid rgba(79,70,229,0.16);
    box-shadow: 0 36px 84px rgba(30, 27, 75, 0.14);
    overflow: hidden; display: flex; flex-direction: column; z-index: 25;
  }}
  .b-head {{ height: 42px; background: #F8FAFC; border-bottom: 1px solid #E2E8F0; display: flex; align-items: center; padding: 0 18px; gap: 8px; }}
  .b-dot {{ width: 11px; height: 11px; border-radius: 50%; }}
  .b-addr {{ margin-left: 12px; font-size: 13px; font-weight: 700; color: #475569; }}
  .b-screen {{ flex: 1; overflow: hidden; }}
  .b-screen canvas {{ width: 100%; height: 100%; display: block; object-fit: cover; }}

  /* Bottom Bento Telemetry Strip */
  .bottom-strip {{ position: absolute; bottom: 44px; left: 88px; right: 88px; display: grid; grid-template-columns: repeat(4, 1fr); gap: 18px; z-index: 30; }}
  .bt-tile {{ background: rgba(255,255,255,0.94); border: 1.5px solid #E0E7FF; border-radius: 20px; padding: 16px 20px; box-shadow: 0 12px 26px rgba(30,27,75,0.06); }}
  .bt-k {{ font-size: 17px; font-weight: 800; color: #1E1B4B; margin-bottom: 3px; }}
  .bt-v {{ font-size: 13.5px; font-weight: 600; color: #64748B; }}

  .lockup {{ position: absolute; inset: 0; z-index: 60; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; background: radial-gradient(circle, rgba(243,246,254,0.97), rgba(236,254,255,0.99)); pointer-events: none; }}
  .cl-b {{ padding: 10px 22px; border-radius: 999px; background: #E0E7FF; color: #3730A3; font-size: 16px; font-weight: 800; margin-bottom: 20px; }}
  .cl-t {{ font-size: 76px; font-weight: 800; letter-spacing: -0.04em; color: #1E1B4B; margin-bottom: 14px; }}
  .cl-tg {{ font-size: 28px; font-weight: 700; color: #0D9488; margin-bottom: 14px; max-width: 900px; }}
  .cl-cr {{ font-size: 20px; font-weight: 600; color: #475569; }}
  .curtain {{ position: absolute; inset: 0; background: #F3F6FE; z-index: 80; pointer-events: none; }}
</style></head>
<body>
<div class="stage">
  <div class="blob b1"></div><div class="blob b2"></div>
  <div class="topbar" id="topbar">
    <div class="tb-pill"><span class="tb-dot"></span> UKM ASC DAQ 2026 · PENDAMPING HAFALAN ADAPTIF</div>
    <div class="tb-right"><span>07 / 13 · HIFZFLOW</span><div class="progress-track"><div class="progress-fill" id="topProgress"></div></div></div>
  </div>
  <div class="top-center" id="topCenter">
    <div>
      <div class="hf-title">HIFZFLOW</div>
      <div class="hf-sub">Pendamping Qur'ani Harian Berbasis Murajaah Adaptif</div>
    </div>
    <div class="steps-pills">
      <div class="sp" id="sp1">Read</div>
      <div class="sp" id="sp2">Remember</div>
      <div class="sp" id="sp3">Learn</div>
      <div class="sp" id="sp4">Practice</div>
      <div class="sp" id="sp5">Reflect</div>
    </div>
  </div>
  <div class="center-browser" id="centerBrowser">
    <div class="b-head">
      <div class="b-dot" style="background:#FF5F56"></div><div class="b-dot" style="background:#FFBD2E"></div><div class="b-dot" style="background:#27C93F"></div>
      <div class="b-addr">🔒 hifzflow.app · Memory Map &amp; Portal Musyrif</div>
    </div>
    <div class="b-screen"><canvas id="vidCv" width="1200" height="580"></canvas></div>
  </div>
  <div class="bottom-strip" id="bottomStrip">
    <div class="bt-tile" id="bt1"><div class="bt-k">🧠 Smart Murajaah</div><div class="bt-v">Spaced repetition menjaga kuatnya hafalan</div></div>
    <div class="bt-tile" id="bt2"><div class="bt-k">🗺️ Qur'an Memory Map</div><div class="bt-v">Visualisasi progres hafalan secara utuh</div></div>
    <div class="bt-tile" id="bt3"><div class="bt-k">👩‍🏫 Portal Santri &amp; Musyrif</div><div class="bt-v">Pantau setoran, Asmaul Husna &amp; Reflection Journal</div></div>
    <div class="bt-tile" id="bt4"><div class="bt-k">👥 Tim Pembuat</div><div class="bt-v">Dewi Nor Laila · Aisya Jaziera · Rosyada Nur M.</div></div>
  </div>
  <div class="lockup" id="lockup">
    <div class="cl-b">07 / 13 · UKM ASC DAQ 2026</div>
    <div class="cl-t">HIFZFLOW</div>
    <div class="cl-tg">Pendamping Qur'ani Harian Berbasis Murajaah Adaptif untuk Menjaga Hafalan</div>
    <div class="cl-cr">Karya <b>Dewi Nor Laila · Aisya Jaziera · Rosyada Nur Maulidiyah</b></div>
  </div>
  <div class="curtain" id="curtain"></div>
</div>
<script>
{SHARED_FRAME_LOADER}
{EASING_JS}
window.renderFrame = function(fidx, t) {{
  drawVidFrame('vidCv', fidx);
  let cOp = 0;
  if (t < 0.24) cOp = 1 - easeOutCubic(t / 0.24);
  else if (t > 6.26) cOp = easeInOutCubic((t - 6.26) / 0.24);
  el('curtain').style.opacity = cOp.toFixed(4);
  el('topProgress').style.width = `${{(clamp(t/DUR)*100).toFixed(2)}}%`;

  const wLock = easeInOutCubic(prog(t, 5.56, 5.88));
  el('topbar').style.opacity = (easeOutCubic(prog(t,0.02,0.3)) * (1 - wLock)).toFixed(4);
  el('topCenter').style.opacity = (easeOutCubic(prog(t,0.10,0.42)) * (1 - wLock)).toFixed(4);

  const cbIn = easeOutCubic(prog(t, 0.06, 0.56));
  el('centerBrowser').style.opacity = (1 - wLock).toFixed(4);
  el('centerBrowser').style.transform = `translateY(${{((1-cbIn)*32).toFixed(1)}}px) perspective(1600px) rotateX(${{((1-cbIn)*6).toFixed(2)}}deg) scale(${{(0.95+0.05*cbIn).toFixed(4)}})`;

  [1,2,3,4,5].forEach((k, idx) => el('sp'+k).classList.toggle('lit', t >= 0.7 + idx*0.72));

  el('bottomStrip').style.opacity = (1 - wLock).toFixed(4);
  [0.85, 1.35, 1.85, 2.35].forEach((bt, i) => {{
    const p = easeOutBack(prog(t, bt, bt + 0.34));
    const card = el('bt' + (i + 1));
    card.style.opacity = clamp(prog(t, bt, bt + 0.16)).toFixed(3);
    card.style.transform = `translateY(${{((1-p)*22).toFixed(1)}}px)`;
  }});

  el('lockup').style.opacity = wLock.toFixed(4);
  el('lockup').style.transform = `scale(${{(0.94 + 0.06*easeOutCubic(prog(t,5.56,5.96))).toFixed(4)}})`;
}};
</script></body></html>"""
    with open(os.path.join(OUT_DIR, "07_hifzflow_show.html"), "w", encoding="utf-8") as f:
        f.write(html)


def write_08_baitulamanah():
    # Gaya B1: Problem -> Anti-Gharar Shield Cards Left/Top + Trimmed Portal Viewport Bottom-Right (Warm Pine-Coral Studio)
    html = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8" />
<title>Baitul Amanah — 16:9 Showcase</title>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #FAF8F4; font-family: 'Plus Jakarta Sans', system-ui, sans-serif; color: #16221C; }}
  .stage {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; background: linear-gradient(135deg, #FAF8F4 0%, #F1F8F5 55%, #FFF4F2 100%); }}
  .blob {{ position: absolute; border-radius: 50%; filter: blur(95px); pointer-events: none; }}
  .b1 {{ width: 760px; height: 760px; background: rgba(15, 118, 110, 0.18); top: -180px; right: -100px; }}
  .b2 {{ width: 660px; height: 660px; background: rgba(225, 29, 72, 0.12); bottom: -200px; left: -120px; }}

  .topbar {{ position: absolute; top: 38px; left: 88px; right: 88px; height: 42px; display: flex; align-items: center; justify-content: space-between; z-index: 40; }}
  .tb-pill {{ display: inline-flex; align-items: center; gap: 10px; padding: 8px 18px; border-radius: 999px; background: rgba(255,255,255,0.9); border: 1.5px solid rgba(15,118,110,0.22); font-size: 14px; font-weight: 800; color: #115E59; text-transform: uppercase; letter-spacing: 0.04em; }}
  .tb-dot {{ width: 9px; height: 9px; border-radius: 50%; background: #0D9488; }}
  .tb-right {{ display: flex; align-items: center; gap: 16px; font-size: 15px; font-weight: 700; color: #475569; }}
  .progress-track {{ width: 145px; height: 7px; border-radius: 999px; background: rgba(15,118,110,0.12); overflow: hidden; }}
  .progress-fill {{ height: 100%; width: 0%; border-radius: 999px; background: linear-gradient(90deg, #0D9488, #E11D48); }}

  .main-wrap {{ position: absolute; inset: 104px 88px 56px 88px; display: flex; flex-direction: column; gap: 26px; z-index: 25; }}
  .top-bento-row {{ display: grid; grid-template-columns: 1.3fr 1fr 1fr; gap: 20px; height: 225px; }}
  .tb-hero-card {{ background: linear-gradient(135deg, #134E4A, #0F766E); color: #fff; border-radius: 26px; padding: 28px 32px; display: flex; flex-direction: column; justify-content: center; box-shadow: 0 22px 44px rgba(19,78,74,0.20); }}
  .ba-title {{ font-size: 46px; font-weight: 800; letter-spacing: -0.03em; line-height: 1.05; margin-bottom: 10px; }}
  .ba-tag {{ font-size: 18px; font-weight: 600; color: #CCFBF1; }}

  .shield-card {{ background: rgba(255,255,255,0.95); border: 1.5px solid #E2E8F0; border-radius: 26px; padding: 24px 26px; box-shadow: 0 18px 36px rgba(15,23,42,0.06); display: flex; flex-direction: column; justify-content: space-between; }}
  .sc-badge {{ align-self: flex-start; padding: 6px 14px; border-radius: 999px; font-size: 13px; font-weight: 800; }}
  .sc-h {{ font-size: 22px; font-weight: 800; color: #0F172A; margin-top: 8px; }}
  .sc-p {{ font-size: 14.5px; color: #475569; font-weight: 500; }}

  .lower-row {{ flex: 1; display: flex; gap: 28px; align-items: stretch; }}
  .vid-win {{ flex: 1; background: #fff; border-radius: 26px; border: 1.5px solid rgba(15,118,110,0.16); box-shadow: 0 28px 60px rgba(15,23,42,0.10); overflow: hidden; display: flex; flex-direction: column; }}
  .vw-bar {{ height: 40px; background: #F8FAFC; border-bottom: 1px solid #E2E8F0; display: flex; align-items: center; padding: 0 18px; gap: 8px; font-size: 13px; font-weight: 700; color: #475569; }}
  .vw-body {{ flex: 1; overflow: hidden; }}
  .vw-body canvas {{ width: 100%; height: 100%; display: block; object-fit: cover; }}

  .side-info {{ width: 410px; display: flex; flex-direction: column; gap: 16px; }}
  .si-card {{ flex: 1; background: rgba(255,255,255,0.94); border: 1.5px solid #D1FAE5; border-radius: 24px; padding: 24px; display: flex; flex-direction: column; justify-content: center; box-shadow: 0 16px 32px rgba(15,118,110,0.06); }}

  .lockup {{ position: absolute; inset: 0; z-index: 60; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; background: radial-gradient(circle, rgba(250,248,244,0.97), rgba(241,248,245,0.99)); pointer-events: none; }}
  .cl-b {{ padding: 10px 22px; border-radius: 999px; background: #CCFBF1; color: #115E59; font-size: 16px; font-weight: 800; margin-bottom: 20px; }}
  .cl-t {{ font-size: 76px; font-weight: 800; letter-spacing: -0.04em; color: #134E4A; margin-bottom: 14px; }}
  .cl-tg {{ font-size: 27px; font-weight: 700; color: #E11D48; margin-bottom: 14px; max-width: 920px; }}
  .cl-cr {{ font-size: 20px; font-weight: 600; color: #475569; }}
  .curtain {{ position: absolute; inset: 0; background: #FAF8F4; z-index: 80; pointer-events: none; }}
</style></head>
<body>
<div class="stage">
  <div class="blob b1"></div><div class="blob b2"></div>
  <div class="topbar" id="topbar">
    <div class="tb-pill"><span class="tb-dot"></span> UKM ASC DAQ 2026 · MUAMALAH &amp; KEUANGAN KELUARGA</div>
    <div class="tb-right"><span>08 / 13 · Baitul-Amanah</span><div class="progress-track"><div class="progress-fill" id="topProgress"></div></div></div>
  </div>
  <div class="main-wrap" id="mainWrap">
    <div class="top-bento-row">
      <div class="tb-hero-card" id="heroCard">
        <div class="ba-title">Baitul-Amanah</div>
        <div class="ba-tag">Aplikasi Muamalah Keluarga · Transparansi Finansial &amp; Anti-Gharar</div>
      </div>
      <div class="shield-card" id="sh1">
        <div class="sc-badge" id="shB1" style="background:#FFE4E6; color:#BE123C;">⚠ Jeratan Pinjol Ilegal &amp; Judol</div>
        <div><div class="sc-h" id="shH1">Proteksi Aktif Keluarga</div><div class="sc-p">Deteksi dini pola transaksi &amp; langkah pemulihan islami</div></div>
      </div>
      <div class="shield-card" id="sh2">
        <div class="sc-badge" style="background:#DCFCE7; color:#166534;">💚 Ruang Qur'ani Keluarga</div>
        <div><div class="sc-h">Keseimbangan &amp; Sedekah</div><div class="sc-p">Anggaran transparan berlandaskan ayat-ayat muamalah</div></div>
      </div>
    </div>

    <div class="lower-row">
      <div class="vid-win" id="vidWin">
        <div class="vw-bar"><span>🔒</span><span>baitul-amanah.app · Demo Interaktif Kelola Keuangan Keluarga</span></div>
        <div class="vw-body"><canvas id="vidCv" width="1120" height="540"></canvas></div>
      </div>
      <div class="side-info">
        <div class="si-card" id="si1">
          <div style="font-size:32px; margin-bottom:8px;">🛡️</div>
          <div style="font-size:21px; font-weight:800; color:#134E4A; margin-bottom:6px;">Anti-Gharar &amp; Riba</div>
          <div style="font-size:14.5px; color:#475569; font-weight:500; line-height:1.45;">Menjaga ketahanan finansial keluarga dari jeratan judi online &amp; pinjaman ilegal.</div>
        </div>
        <div class="si-card" id="si2" style="background:linear-gradient(135deg,#FFFFFF,#F0FDF4);">
          <div style="font-size:13px; font-weight:800; color:#0D9488; text-transform:uppercase; letter-spacing:0.05em;">Pembuat Karya</div>
          <div style="font-size:24px; font-weight:800; color:#0F172A; margin:6px 0;">Siti Nabila Septiani</div>
          <div style="font-size:14px; font-weight:600; color:#64748B;">NIM 240131604656 · AI Studio Prototype</div>
        </div>
      </div>
    </div>
  </div>
  <div class="lockup" id="lockup">
    <div class="cl-b">08 / 13 · UKM ASC DAQ 2026</div>
    <div class="cl-t">Baitul-Amanah</div>
    <div class="cl-tg">Aplikasi Muamalah Keluarga — Transparansi Finansial &amp; Proteksi Anti-Gharar</div>
    <div class="cl-cr">Karya <b>Siti Nabila Septiani</b></div>
  </div>
  <div class="curtain" id="curtain"></div>
</div>
<script>
{SHARED_FRAME_LOADER}
{EASING_JS}
window.renderFrame = function(fidx, t) {{
  drawVidFrame('vidCv', fidx);
  let cOp = 0;
  if (t < 0.24) cOp = 1 - easeOutCubic(t / 0.24);
  else if (t > 6.26) cOp = easeInOutCubic((t - 6.26) / 0.24);
  el('curtain').style.opacity = cOp.toFixed(4);
  el('topProgress').style.width = `${{(clamp(t/DUR)*100).toFixed(2)}}%`;

  const wLock = easeInOutCubic(prog(t, 5.56, 5.88));
  el('topbar').style.opacity = (easeOutCubic(prog(t,0.02,0.3)) * (1 - wLock)).toFixed(4);
  el('mainWrap').style.opacity = (1 - wLock).toFixed(4);

  const vwIn = easeOutCubic(prog(t, 0.12, 0.58));
  el('vidWin').style.transform = `translateY(${{((1-vwIn)*30).toFixed(1)}}px) scale(${{(0.96+0.04*vwIn).toFixed(4)}})`;

  if (t >= 1.35) {{
    el('shB1').textContent = '🛡️ Proteksi Anti-Gharar Aktif ✓';
    el('shB1').style.background = '#DCFCE7';
    el('shB1').style.color = '#166534';
  }}

  ['heroCard', 'sh1', 'sh2', 'si1', 'si2'].forEach((id, i) => {{
    const p = easeOutBack(prog(t, 0.08 + i*0.28, 0.44 + i*0.28));
    el(id).style.opacity = clamp(prog(t, 0.08 + i*0.28, 0.22 + i*0.28)).toFixed(3);
    el(id).style.transform = `translateY(${{((1-p)*22).toFixed(1)}}px)`;
  }});

  el('lockup').style.opacity = wLock.toFixed(4);
  el('lockup').style.transform = `scale(${{(0.94 + 0.06*easeOutCubic(prog(t,5.56,5.96))).toFixed(4)}})`;
}};
</script></body></html>"""
    with open(os.path.join(OUT_DIR, "08_baitulamanah_show.html"), "w", encoding="utf-8") as f:
        f.write(html)


def write_09_atsar():
    # Gaya B2: Sunlit 2.5D Lifestyle Cinema Frame Left + Progressive Amanah Status Flow (Reported -> Verified -> Audited) Right
    html = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8" />
<title>Atsar — 16:9 Showcase</title>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #FDFBF5; font-family: 'Plus Jakarta Sans', system-ui, sans-serif; color: #1C1917; }}
  .stage {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; background: linear-gradient(135deg, #FDFBF5 0%, #FFF7E6 48%, #EFFAF4 100%); }}
  .blob {{ position: absolute; border-radius: 50%; filter: blur(95px); pointer-events: none; }}
  .b1 {{ width: 760px; height: 760px; background: rgba(217, 119, 6, 0.16); top: -200px; left: -120px; }}
  .b2 {{ width: 680px; height: 680px; background: rgba(16, 185, 129, 0.16); bottom: -200px; right: -100px; }}

  .topbar {{ position: absolute; top: 38px; left: 88px; right: 88px; height: 42px; display: flex; align-items: center; justify-content: space-between; z-index: 40; }}
  .tb-pill {{ display: inline-flex; align-items: center; gap: 10px; padding: 8px 18px; border-radius: 999px; background: rgba(255,255,255,0.92); border: 1.5px solid rgba(180,83,9,0.22); font-size: 14px; font-weight: 800; color: #92400E; text-transform: uppercase; letter-spacing: 0.04em; }}
  .tb-dot {{ width: 9px; height: 9px; border-radius: 50%; background: #D97706; }}
  .tb-right {{ display: flex; align-items: center; gap: 16px; font-size: 15px; font-weight: 700; color: #57534E; }}
  .progress-track {{ width: 145px; height: 7px; border-radius: 999px; background: rgba(180,83,9,0.12); overflow: hidden; }}
  .progress-fill {{ height: 100%; width: 0%; border-radius: 999px; background: linear-gradient(90deg, #D97706, #059669); }}

  .split-stage {{ position: absolute; inset: 110px 88px 66px 88px; display: flex; align-items: center; gap: 56px; z-index: 25; perspective: 1800px; }}
  .cinema-card {{
    width: 960px; height: 617px; border-radius: 32px; overflow: hidden;
    border: 6px solid #FFFFFF; box-shadow: 0 38px 80px rgba(120, 53, 15, 0.16);
    flex-shrink: 0; position: relative; background: #1C1917;
  }}
  .cinema-card canvas {{ width: 100%; height: 100%; display: block; object-fit: cover; }}
  .live-chip {{ position: absolute; top: 20px; left: 20px; padding: 8px 16px; border-radius: 999px; background: rgba(255,255,255,0.92); color: #065F46; font-size: 13px; font-weight: 800; box-shadow: 0 8px 20px rgba(0,0,0,0.12); }}

  .right-panel {{ flex: 1; display: flex; flex-direction: column; gap: 20px; }}
  .ats-title {{ font-size: 60px; font-weight: 800; letter-spacing: -0.04em; color: #064E3B; line-height: 1; }}
  .ats-sub {{ font-size: 21px; font-weight: 600; color: #57534E; line-height: 1.45; }}

  .pipe-box {{ display: flex; flex-direction: column; gap: 14px; margin: 6px 0; }}
  .pipe-step {{
    background: rgba(255,255,255,0.92); border: 2px solid #E7E5E4; border-radius: 20px;
    padding: 18px 22px; display: flex; align-items: center; gap: 16px;
    box-shadow: 0 10px 24px rgba(120,53,15,0.05);
  }}
  .pipe-step.lit {{ border-color: #10B981; background: #ECFDF5; box-shadow: 0 14px 30px rgba(16,185,129,0.16); }}
  .ps-dot {{ width: 42px; height: 42px; border-radius: 12px; background: #F5F5F4; display: flex; align-items: center; justify-content: center; font-size: 20px; flex-shrink: 0; }}
  .pipe-step.lit .ps-dot {{ background: #10B981; color: #fff; }}
  .ps-t {{ font-size: 19px; font-weight: 800; color: #1C1917; }}
  .ps-s {{ font-size: 14px; font-weight: 600; color: #57534E; }}
  .ps-badge {{ margin-left: auto; font-size: 12px; font-weight: 800; padding: 6px 12px; border-radius: 999px; background: #FEF3C7; color: #92400E; }}
  .pipe-step.lit .ps-badge {{ background: #059669; color: #fff; }}

  .auth-box {{ background: rgba(255,255,255,0.94); border: 1.5px solid #D1FAE5; border-radius: 20px; padding: 16px 22px; }}

  .lockup {{ position: absolute; inset: 0; z-index: 60; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; background: radial-gradient(circle, rgba(253,251,245,0.97), rgba(255,247,230,0.99)); pointer-events: none; }}
  .cl-b {{ padding: 10px 22px; border-radius: 999px; background: #FEF3C7; color: #92400E; font-size: 16px; font-weight: 800; margin-bottom: 20px; }}
  .cl-t {{ font-size: 76px; font-weight: 800; letter-spacing: -0.04em; color: #064E3B; margin-bottom: 14px; }}
  .cl-tg {{ font-size: 28px; font-weight: 700; color: #B45309; margin-bottom: 14px; max-width: 900px; }}
  .cl-cr {{ font-size: 20px; font-weight: 600; color: #475569; }}
  .curtain {{ position: absolute; inset: 0; background: #FDFBF5; z-index: 80; pointer-events: none; }}
</style></head>
<body>
<div class="stage">
  <div class="blob b1"></div><div class="blob b2"></div>
  <div class="topbar" id="topbar">
    <div class="tb-pill"><span class="tb-dot"></span> UKM ASC DAQ 2026 · TRANSPARANSI WAKAF &amp; DONASI</div>
    <div class="tb-right"><span>09 / 13 · Atsar</span><div class="progress-track"><div class="progress-fill" id="topProgress"></div></div></div>
  </div>
  <div class="split-stage" id="splitStage">
    <div class="cinema-card" id="cinemaCard">
      <canvas id="vidCv" width="960" height="617"></canvas>
      <div class="live-chip">🌿 Prinsip Amanah Qur'ani · keen-galaxy-kzhr5.sites.repaint.com</div>
    </div>
    <div class="right-panel">
      <div>
        <div class="ats-title">Atsar</div>
        <div class="ats-sub">Transparansi Akuntabilitas Wakaf &amp; Donasi dengan Verifikasi Berjenjang</div>
      </div>
      <div class="pipe-box">
        <div class="pipe-step" id="ps1"><div class="ps-dot">📝</div><div><div class="ps-t">1. Reported</div><div class="ps-s">Pencatatan program, aset wakaf &amp; bukti penyaluran</div></div><div class="ps-badge">Step 1</div></div>
        <div class="pipe-step" id="ps2"><div class="ps-dot">🔎</div><div><div class="ps-t">2. Verified</div><div class="ps-s">Pemeriksaan berlapis oleh lembaga &amp; donatur</div></div><div class="ps-badge">Step 2</div></div>
        <div class="pipe-step" id="ps3"><div class="ps-dot">✅</div><div><div class="ps-t">3. Audited</div><div class="ps-s">Dashboard publik &amp; Pusat Laporan PDF transparan</div></div><div class="ps-badge">Tuntas ✓</div></div>
      </div>
      <div class="auth-box">
        <div style="font-size:17px; font-weight:800; color:#064E3B;">Sahda Tsabita Khansa &amp; Fitri Salwa Hervanda</div>
        <div style="font-size:13.5px; font-weight:600; color:#64748B;">Dashboard Lembaga · Donatur · Publik</div>
      </div>
    </div>
  </div>
  <div class="lockup" id="lockup">
    <div class="cl-b">09 / 13 · UKM ASC DAQ 2026</div>
    <div class="cl-t">Atsar</div>
    <div class="cl-tg">Website Transparansi Akuntabilitas Wakaf &amp; Donasi Berbasis Prinsip Amanah Qur'ani</div>
    <div class="cl-cr">Karya <b>Sahda Tsabita Khansa &amp; Fitri Salwa Hervanda</b></div>
  </div>
  <div class="curtain" id="curtain"></div>
</div>
<script>
{SHARED_FRAME_LOADER}
{EASING_JS}
window.renderFrame = function(fidx, t) {{
  drawVidFrame('vidCv', fidx);
  let cOp = 0;
  if (t < 0.24) cOp = 1 - easeOutCubic(t / 0.24);
  else if (t > 6.26) cOp = easeInOutCubic((t - 6.26) / 0.24);
  el('curtain').style.opacity = cOp.toFixed(4);
  el('topProgress').style.width = `${{(clamp(t/DUR)*100).toFixed(2)}}%`;

  const wLock = easeInOutCubic(prog(t, 5.56, 5.88));
  el('topbar').style.opacity = (easeOutCubic(prog(t,0.02,0.3)) * (1 - wLock)).toFixed(4);
  el('splitStage').style.opacity = (1 - wLock).toFixed(4);

  const cIn = easeOutCubic(prog(t, 0.06, 0.56));
  el('cinemaCard').style.transform = `translateY(${{((1-cIn)*30).toFixed(1)}}px) rotateY(${{(6 - cIn*3 + Math.sin(t*1.1)*1.4).toFixed(2)}}deg) scale(${{(0.95+0.05*cIn).toFixed(4)}})`;

  [1.20, 2.25, 3.30].forEach((pt, i) => {{
    const ps = el('ps' + (i + 1));
    ps.classList.toggle('lit', t >= pt);
    const bump = (t >= pt && t <= pt + 0.30) ? Math.sin(prog(t, pt, pt+0.30)*Math.PI)*0.03 : 0;
    ps.style.transform = `scale(${{(1 + bump).toFixed(4)}})`;
  }});

  el('lockup').style.opacity = wLock.toFixed(4);
  el('lockup').style.transform = `scale(${{(0.94 + 0.06*easeOutCubic(prog(t,5.56,5.96))).toFixed(4)}})`;
}};
</script></body></html>"""
    with open(os.path.join(OUT_DIR, "09_atsar_show.html"), "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    write_06_almumtazah()
    write_07_hifzflow()
    write_08_baitulamanah()
    write_09_atsar()
    print("Generated 06-09 Web HTML scenes.")
