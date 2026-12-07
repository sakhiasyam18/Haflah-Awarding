import os

OUT_DIR = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9"

from generate_web_06_09 import SHARED_FRAME_LOADER, EASING_JS


def write_10_fiqihpedia():
    html = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8" />
<title>Fiqih Pedia — 16:9 Showcase</title>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #F4FAF9; font-family: 'Plus Jakarta Sans', system-ui, sans-serif; color: #0F2E2B; }}
  .stage {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; background: linear-gradient(135deg, #F4FAF9 0%, #E6F6F3 52%, #FFF9F0 100%); }}
  .blob {{ position: absolute; border-radius: 50%; filter: blur(95px); pointer-events: none; }}
  .b1 {{ width: 760px; height: 760px; background: rgba(13, 148, 136, 0.20); top: -200px; left: -120px; }}
  .b2 {{ width: 660px; height: 660px; background: rgba(245, 158, 11, 0.16); bottom: -200px; right: -100px; }}

  .topbar {{ position: absolute; top: 38px; left: 88px; right: 88px; height: 42px; display: flex; align-items: center; justify-content: space-between; z-index: 40; }}
  .tb-pill {{ display: inline-flex; align-items: center; gap: 10px; padding: 8px 18px; border-radius: 999px; background: rgba(255,255,255,0.92); border: 1.5px solid rgba(13,148,136,0.22); font-size: 14px; font-weight: 800; color: #0F766E; text-transform: uppercase; letter-spacing: 0.04em; }}
  .tb-dot {{ width: 9px; height: 9px; border-radius: 50%; background: #0D9488; }}
  .tb-right {{ display: flex; align-items: center; gap: 16px; font-size: 15px; font-weight: 700; color: #475569; }}
  .progress-track {{ width: 145px; height: 7px; border-radius: 999px; background: rgba(13,148,136,0.12); overflow: hidden; }}
  .progress-fill {{ height: 100%; width: 0%; border-radius: 999px; background: linear-gradient(90deg, #0D9488, #D97706); }}

  .split {{ position: absolute; inset: 106px 88px 58px 88px; display: flex; align-items: center; gap: 66px; z-index: 25; perspective: 1800px; }}
  .phone-shell {{
    width: 408px; height: 742px; border-radius: 50px;
    background: linear-gradient(155deg, #1E293B, #0F172A); padding: 11px;
    box-shadow: 0 38px 82px rgba(15, 46, 43, 0.25), 0 0 0 2px rgba(255,255,255,0.45);
    flex-shrink: 0; position: relative;
  }}
  .phone-sc {{ width: 100%; height: 100%; border-radius: 40px; overflow: hidden; background: #fff; }}
  .phone-sc canvas {{ width: 100%; height: 100%; display: block; object-fit: cover; }}

  .right-hub {{ flex: 1; display: flex; flex-direction: column; gap: 22px; }}
  .fp-h1 {{ font-size: 58px; font-weight: 800; letter-spacing: -0.04em; color: #0F2E2B; line-height: 1.05; }}
  .fp-sub {{ font-size: 21px; font-weight: 600; color: #0F766E; line-height: 1.4; margin-top: 6px; }}

  .mazhab-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
  .m-card {{
    background: rgba(255,255,255,0.94); border: 2px solid #CCFBF1; border-radius: 22px;
    padding: 20px 24px; box-shadow: 0 14px 30px rgba(13,148,136,0.06);
    display: flex; align-items: center; gap: 16px;
  }}
  .m-card.lit {{ border-color: #0D9488; background: #F0FDFA; box-shadow: 0 18px 38px rgba(13,148,136,0.18); }}
  .m-ico {{ width: 48px; height: 48px; border-radius: 14px; background: #CCFBF1; display: flex; align-items: center; justify-content: center; font-size: 24px; flex-shrink: 0; }}
  .m-t {{ font-size: 20px; font-weight: 800; color: #0F2E2B; }}
  .m-s {{ font-size: 13.5px; font-weight: 600; color: #64748B; margin-top: 2px; }}

  .chips-row {{ display: flex; gap: 12px; flex-wrap: wrap; }}
  .f-chip {{ padding: 10px 18px; border-radius: 14px; background: rgba(255,255,255,0.92); border: 1.5px solid #E2E8F0; font-size: 15px; font-weight: 800; color: #0F766E; }}

  .auth-bar {{ background: rgba(255,255,255,0.95); border: 1.5px solid #99F6E4; border-radius: 20px; padding: 16px 24px; display: flex; justify-content: space-between; align-items: center; }}

  .lockup {{ position: absolute; inset: 0; z-index: 60; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; background: radial-gradient(circle, rgba(244,250,249,0.97), rgba(230,246,243,0.99)); pointer-events: none; }}
  .cl-b {{ padding: 10px 22px; border-radius: 999px; background: #CCFBF1; color: #0F766E; font-size: 16px; font-weight: 800; margin-bottom: 20px; }}
  .cl-t {{ font-size: 76px; font-weight: 800; letter-spacing: -0.04em; color: #0F2E2B; margin-bottom: 14px; }}
  .cl-tg {{ font-size: 27px; font-weight: 700; color: #0D9488; margin-bottom: 14px; max-width: 920px; }}
  .cl-cr {{ font-size: 20px; font-weight: 600; color: #475569; }}
  .curtain {{ position: absolute; inset: 0; background: #F4FAF9; z-index: 80; pointer-events: none; }}
</style></head>
<body>
<div class="stage">
  <div class="blob b1"></div><div class="blob b2"></div>
  <div class="topbar" id="topbar">
    <div class="tb-pill"><span class="tb-dot"></span> UKM ASC DAQ 2026 · ENSIKLOPEDI FIQIH DIGITAL</div>
    <div class="tb-right"><span>10 / 13 · Fiqih Pedia</span><div class="progress-track"><div class="progress-fill" id="topProgress"></div></div></div>
  </div>
  <div class="split" id="split">
    <div class="phone-shell" id="phoneShell">
      <div class="phone-sc"><canvas id="vidCv" width="388" height="720"></canvas></div>
    </div>
    <div class="right-hub">
      <div>
        <div class="fp-h1">Fiqih Pedia</div>
        <div class="fp-sub">Navigasi Literasi Modern dalam Ensiklopedi Fiqih Islam Empat Mazhab Berbasis Al-Qur'an</div>
      </div>
      <div class="mazhab-grid">
        <div class="m-card" id="mz1"><div class="m-ico">🌿</div><div><div class="m-t">Mazhab Hanafi</div><div class="m-s">Komparasi dalil &amp; kaidah fiqih</div></div></div>
        <div class="m-card" id="mz2"><div class="m-ico">📜</div><div><div class="m-t">Mazhab Maliki</div><div class="m-s">Landasan amaliyah &amp; kitab mu'tabar</div></div></div>
        <div class="m-card" id="mz3"><div class="m-ico">🕌</div><div><div class="m-t">Mazhab Syafi'i</div><div class="m-s">Panduan ibadah mayoritas Nusantara</div></div></div>
        <div class="m-card" id="mz4"><div class="m-ico">⚖️</div><div><div class="m-t">Mazhab Hambali</div><div class="m-s">Rujukan nas &amp; fiqih kontemporer</div></div></div>
      </div>
      <div class="chips-row">
        <div class="f-chip">🔍 Pencarian Hukum</div>
        <div class="f-chip">📖 Quran Mode</div>
        <div class="f-chip">🎥 Tausiyah Online</div>
        <div class="f-chip">📚 Fiqih Kontemporer &amp; Sumber Kitab</div>
      </div>
      <div class="auth-bar">
        <div><div style="font-size:18px;font-weight:800;color:#0F2E2B;">Fitri Salwa Hervanda &amp; Sahda Tsabita Khansa</div><div style="font-size:13.5px;font-weight:600;color:#64748B;">FIP Universitas Negeri Malang · s.id/Prototype_FiqihPedia</div></div>
        <div style="padding:8px 16px;border-radius:12px;background:#0D9488;color:#fff;font-weight:800;font-size:13px;">4 Mazhab App</div>
      </div>
    </div>
  </div>
  <div class="lockup" id="lockup">
    <div class="cl-b">10 / 13 · UKM ASC DAQ 2026</div>
    <div class="cl-t">Fiqih Pedia</div>
    <div class="cl-tg">Navigasi Literasi Modern dalam Ensiklopedi Fiqih Islam Empat Mazhab</div>
    <div class="cl-cr">Karya <b>Fitri Salwa Hervanda &amp; Sahda Tsabita Khansa</b></div>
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
  el('split').style.opacity = (1 - wLock).toFixed(4);

  const pIn = easeOutCubic(prog(t, 0.05, 0.55));
  el('phoneShell').style.transform = `translateY(${{((1-pIn)*36).toFixed(1)}}px) rotateY(${{(8 - pIn*3 + Math.sin(t*1.3)*1.6).toFixed(2)}}deg)`;

  const activeMz = Math.floor((t - 0.8) / 0.95) % 4;
  [1,2,3,4].forEach((k, i) => {{
    el('mz' + k).classList.toggle('lit', t >= 0.8 && activeMz === i);
  }});

  el('lockup').style.opacity = wLock.toFixed(4);
  el('lockup').style.transform = `scale(${{(0.94 + 0.06*easeOutCubic(prog(t,5.56,5.96))).toFixed(4)}})`;
}};
</script></body></html>"""
    with open(os.path.join(OUT_DIR, "10_fiqihpedia_show.html"), "w", encoding="utf-8") as f:
        f.write(html)


def write_11_khatin():
    # Gaya C1: Elevated Warm Studio Calligraphy Desk + AI Scanner & Ghost Tracing Chips
    html = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8" />
<title>KHATIN — 16:9 Showcase</title>
<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #FAF7F0; font-family: 'Plus Jakarta Sans', system-ui, sans-serif; color: #1C1917; }}
  .stage {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; background: linear-gradient(135deg, #FAF7F0 0%, #F1F6EC 52%, #FDF6E7 100%); }}
  .blob {{ position: absolute; border-radius: 50%; filter: blur(95px); pointer-events: none; }}
  .b1 {{ width: 760px; height: 760px; background: rgba(16, 185, 129, 0.16); top: -180px; right: -100px; }}
  .b2 {{ width: 680px; height: 680px; background: rgba(217, 119, 6, 0.16); bottom: -200px; left: -100px; }}
  .qalam-wm {{ position: absolute; font-family: 'Amiri', serif; font-size: 420px; color: rgba(6, 95, 70, 0.055); top: 80px; left: 40px; pointer-events: none; line-height: 1; }}

  .topbar {{ position: absolute; top: 38px; left: 88px; right: 88px; height: 42px; display: flex; align-items: center; justify-content: space-between; z-index: 40; }}
  .tb-pill {{ display: inline-flex; align-items: center; gap: 10px; padding: 8px 18px; border-radius: 999px; background: rgba(255,255,255,0.92); border: 1.5px solid rgba(5,150,105,0.22); font-size: 14px; font-weight: 800; color: #065F46; text-transform: uppercase; letter-spacing: 0.04em; }}
  .tb-dot {{ width: 9px; height: 9px; border-radius: 50%; background: #059669; }}
  .tb-right {{ display: flex; align-items: center; gap: 16px; font-size: 15px; font-weight: 700; color: #57534E; }}
  .progress-track {{ width: 145px; height: 7px; border-radius: 999px; background: rgba(5,150,105,0.12); overflow: hidden; }}
  .progress-fill {{ height: 100%; width: 0%; border-radius: 999px; background: linear-gradient(90deg, #059669, #D97706); }}

  .main-stage {{ position: absolute; inset: 106px 88px 56px 88px; display: flex; align-items: center; gap: 52px; z-index: 25; perspective: 1800px; }}
  .left-copy {{ width: 620px; flex-shrink: 0; display: flex; flex-direction: column; gap: 20px; }}
  .kh-badge {{ align-self: flex-start; padding: 7px 16px; border-radius: 999px; background: #FEF3C7; color: #92400E; font-size: 14px; font-weight: 800; }}
  .kh-title {{ font-size: 68px; font-weight: 800; letter-spacing: -0.04em; color: #064E3B; line-height: 1; }}
  .kh-sub {{ font-size: 22px; font-weight: 600; color: #57534E; line-height: 1.42; }}

  .feat-list {{ display: flex; flex-direction: column; gap: 13px; }}
  .fl-card {{ background: rgba(255,255,255,0.94); border: 1.5px solid #D1FAE5; border-radius: 20px; padding: 17px 22px; display: flex; align-items: center; gap: 16px; box-shadow: 0 12px 26px rgba(6,78,59,0.06); }}
  .fl-ico {{ width: 46px; height: 46px; border-radius: 14px; background: #059669; color: #fff; font-size: 21px; display: flex; align-items: center; justify-content: center; flex-shrink: 0; }}
  .fl-t {{ font-size: 18px; font-weight: 800; color: #0F172A; }}
  .fl-s {{ font-size: 13.5px; font-weight: 600; color: #64748B; }}

  .cinema-desk {{
    flex: 1; height: 672px; border-radius: 34px; overflow: hidden;
    border: 6px solid #FFFFFF; box-shadow: 0 38px 82px rgba(28, 25, 23, 0.18);
    position: relative; background: #1C1917;
  }}
  .cinema-desk canvas {{ width: 100%; height: 100%; display: block; object-fit: cover; }}
  .scan-pill {{ position: absolute; bottom: 22px; left: 22px; padding: 10px 18px; border-radius: 999px; background: rgba(6, 78, 59, 0.90); color: #A7F3D0; font-size: 14px; font-weight: 800; backdrop-filter: blur(8px); }}

  .lockup {{ position: absolute; inset: 0; z-index: 60; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; background: radial-gradient(circle, rgba(250,247,240,0.97), rgba(241,246,236,0.99)); pointer-events: none; }}
  .cl-b {{ padding: 10px 22px; border-radius: 999px; background: #D1FAE5; color: #065F46; font-size: 16px; font-weight: 800; margin-bottom: 20px; }}
  .cl-t {{ font-size: 76px; font-weight: 800; letter-spacing: -0.04em; color: #064E3B; margin-bottom: 14px; }}
  .cl-tg {{ font-size: 27px; font-weight: 700; color: #B45309; margin-bottom: 14px; max-width: 920px; }}
  .cl-cr {{ font-size: 20px; font-weight: 600; color: #475569; }}
  .curtain {{ position: absolute; inset: 0; background: #FAF7F0; z-index: 80; pointer-events: none; }}
</style></head>
<body>
<div class="stage">
  <div class="blob b1"></div><div class="blob b2"></div>
  <div class="qalam-wm">ق</div>
  <div class="topbar" id="topbar">
    <div class="tb-pill"><span class="tb-dot"></span> UKM ASC DAQ 2026 · KALIGRAFI AI NASKHI</div>
    <div class="tb-right"><span>11 / 13 · KHATIN</span><div class="progress-track"><div class="progress-fill" id="topProgress"></div></div></div>
  </div>
  <div class="main-stage" id="mainStage">
    <div class="left-copy">
      <div class="kh-badge">Flutter + Canvas API + TensorFlow Lite</div>
      <div class="kh-title">KHATIN</div>
      <div class="kh-sub">Aplikasi Pembelajaran Kaligrafi Huruf Hijaiyah Berbasis Al-Qur'an Terintegrasi AI</div>
      <div class="feat-list">
        <div class="fl-card" id="fl1"><div class="fl-ico">✍️</div><div><div class="fl-t">Ghost Tracing Khat Naskhi</div><div class="fl-s">Panduan goresan presisi proporsi &amp; linearitas</div></div></div>
        <div class="fl-card" id="fl2"><div class="fl-ico">📷</div><div><div class="fl-t">Scan AI Tulisan Kertas</div><div class="fl-s">Deteksi morfologi kaligrafi langsung dari kamera</div></div></div>
        <div class="fl-card" id="fl3"><div class="fl-ico">🔥</div><div><div class="fl-t">Audio Makhroj &amp; Daily Streak</div><div class="fl-s">Leaderboard &amp; galeri karya kaligrafi santri</div></div></div>
      </div>
      <div style="font-size:16px;font-weight:800;color:#065F46;padding-top:4px;">👤 Muhammad Ammar Ayyash &amp; Habibulloh Zamzami</div>
    </div>
    <div class="cinema-desk" id="cinemaDesk">
      <canvas id="vidCv" width="1040" height="646"></canvas>
      <div class="scan-pill" id="scanPill">🤖 AI Trace &amp; Paper Scan Demo</div>
    </div>
  </div>
  <div class="lockup" id="lockup">
    <div class="cl-b">11 / 13 · UKM ASC DAQ 2026</div>
    <div class="cl-t">KHATIN</div>
    <div class="cl-tg">Aplikasi Pembelajaran Kaligrafi Huruf Hijaiyah Berbasis Al-Qur'an Terintegrasi AI</div>
    <div class="cl-cr">Karya <b>Muhammad Ammar Ayyash &amp; Habibulloh Zamzami</b></div>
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
  el('mainStage').style.opacity = (1 - wLock).toFixed(4);

  const cdIn = easeOutCubic(prog(t, 0.05, 0.56));
  el('cinemaDesk').style.transform = `translateY(${{((1-cdIn)*30).toFixed(1)}}px) rotateY(${{((1-cdIn)*-10 + Math.sin(t*1.2)*1.5).toFixed(2)}}deg)`;

  if (t >= 3.2) el('scanPill').textContent = '📷 Scan Kaligrafi Kertas AI · Daily Streak Active!';
  else if (t >= 1.6) el('scanPill').textContent = '✍️ Ghost Tracing Khat Naskhi Interaktif';

  [0.65, 1.35, 2.05].forEach((ft, i) => {{
    const p = easeOutBack(prog(t, ft, ft+0.34));
    el('fl'+(i+1)).style.opacity = clamp(prog(t, ft, ft+0.16)).toFixed(3);
    el('fl'+(i+1)).style.transform = `translateX(${{((1-p)*-32).toFixed(1)}}px)`;
  }});

  el('lockup').style.opacity = wLock.toFixed(4);
  el('lockup').style.transform = `scale(${{(0.94 + 0.06*easeOutCubic(prog(t,5.56,5.96))).toFixed(4)}})`;
}};
</script></body></html>"""
    with open(os.path.join(OUT_DIR, "11_khatin_show.html"), "w", encoding="utf-8") as f:
        f.write(html)


def write_12_learningquran():
    # Gaya C2: Bright Playful Sky & Sunny Pastel Studio (Kids 3-12 Years) + Floating Hijaiyah Cards
    html = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8" />
<title>Learning Qur'an — 16:9 Showcase</title>
<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@700&family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #F0F9FF; font-family: 'Plus Jakarta Sans', system-ui, sans-serif; color: #0F172A; }}
  .stage {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; background: linear-gradient(135deg, #F0F9FF 0%, #FEF9C3 52%, #FDF2F8 100%); }}
  .blob {{ position: absolute; border-radius: 50%; filter: blur(90px); pointer-events: none; }}
  .b1 {{ width: 720px; height: 720px; background: rgba(56, 189, 248, 0.24); top: -180px; left: -120px; }}
  .b2 {{ width: 660px; height: 660px; background: rgba(251, 191, 36, 0.24); bottom: -180px; right: -100px; }}

  .topbar {{ position: absolute; top: 36px; left: 88px; right: 88px; height: 42px; display: flex; align-items: center; justify-content: space-between; z-index: 40; }}
  .tb-pill {{ display: inline-flex; align-items: center; gap: 10px; padding: 8px 18px; border-radius: 999px; background: rgba(255,255,255,0.92); border: 1.5px solid rgba(2,132,199,0.22); font-size: 14px; font-weight: 800; color: #0369A1; text-transform: uppercase; letter-spacing: 0.04em; }}
  .tb-dot {{ width: 9px; height: 9px; border-radius: 50%; background: #0EA5E9; }}
  .tb-right {{ display: flex; align-items: center; gap: 16px; font-size: 15px; font-weight: 700; color: #475569; }}
  .progress-track {{ width: 145px; height: 7px; border-radius: 999px; background: rgba(14,165,233,0.14); overflow: hidden; }}
  .progress-fill {{ height: 100%; width: 0%; border-radius: 999px; background: linear-gradient(90deg, #0EA5E9, #F59E0B); }}

  /* Centered Playful Top Banner + Video Left + Fun Bento Right */
  .play-stage {{ position: absolute; inset: 104px 88px 58px 88px; display: flex; align-items: center; gap: 52px; z-index: 25; perspective: 1800px; }}
  .vid-play {{
    width: 980px; height: 630px; border-radius: 36px; overflow: hidden;
    border: 7px solid #FFFFFF; box-shadow: 0 36px 76px rgba(3, 105, 161, 0.18);
    flex-shrink: 0; position: relative; background: #fff;
  }}
  .vid-play canvas {{ width: 100%; height: 100%; display: block; object-fit: cover; }}
  .letter-float {{
    position: absolute; top: 22px; right: 22px; display: flex; gap: 10px;
  }}
  .lf-tile {{
    width: 62px; height: 62px; border-radius: 18px; background: rgba(255,255,255,0.94);
    box-shadow: 0 10px 22px rgba(0,0,0,0.12); display: flex; align-items: center; justify-content: center;
    font-family: 'Amiri', serif; font-size: 36px; font-weight: 700;
  }}

  .right-kids {{ flex: 1; display: flex; flex-direction: column; gap: 18px; }}
  .kids-badge {{ align-self: flex-start; padding: 8px 18px; border-radius: 999px; background: #FEF08A; color: #854D0E; font-size: 15px; font-weight: 800; }}
  .kids-h {{ font-size: 56px; font-weight: 800; letter-spacing: -0.04em; color: #0369A1; line-height: 1.04; }}
  .kids-sub {{ font-size: 20px; font-weight: 600; color: #475569; line-height: 1.42; }}

  .k-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }}
  .k-card {{ background: rgba(255,255,255,0.95); border-radius: 22px; padding: 20px; border: 2px solid #BAE6FD; box-shadow: 0 12px 26px rgba(14,165,233,0.08); }}
  .k-e {{ font-size: 30px; margin-bottom: 6px; }}
  .k-t {{ font-size: 18px; font-weight: 800; color: #0F172A; }}
  .k-s {{ font-size: 13.5px; color: #64748B; font-weight: 600; margin-top: 2px; }}

  .auth-kids {{ background: #FFFFFF; border-radius: 20px; padding: 16px 22px; border: 1.5px solid #FDE68A; display: flex; justify-content: space-between; align-items: center; }}

  .lockup {{ position: absolute; inset: 0; z-index: 60; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; background: radial-gradient(circle, rgba(240,249,255,0.97), rgba(254,249,195,0.98)); pointer-events: none; }}
  .cl-b {{ padding: 10px 22px; border-radius: 999px; background: #E0F2FE; color: #0369A1; font-size: 16px; font-weight: 800; margin-bottom: 20px; }}
  .cl-t {{ font-size: 76px; font-weight: 800; letter-spacing: -0.04em; color: #0369A1; margin-bottom: 14px; }}
  .cl-tg {{ font-size: 27px; font-weight: 700; color: #D97706; margin-bottom: 14px; max-width: 900px; }}
  .cl-cr {{ font-size: 20px; font-weight: 600; color: #475569; }}
  .curtain {{ position: absolute; inset: 0; background: #F0F9FF; z-index: 80; pointer-events: none; }}
</style></head>
<body>
<div class="stage">
  <div class="blob b1"></div><div class="blob b2"></div>
  <div class="topbar" id="topbar">
    <div class="tb-pill"><span class="tb-dot"></span> UKM ASC DAQ 2026 · EDUKASI HIJAIYAH ANAK</div>
    <div class="tb-right"><span>12 / 13 · Learning Qur'an</span><div class="progress-track"><div class="progress-fill" id="topProgress"></div></div></div>
  </div>
  <div class="play-stage" id="playStage">
    <div class="vid-play" id="vidPlay">
      <canvas id="vidCv" width="980" height="630"></canvas>
      <div class="letter-float">
        <div class="lf-tile" style="color:#0284C7;">بَ</div>
        <div class="lf-tile" style="color:#EA580C;">بُ</div>
        <div class="lf-tile" style="color:#16A34A;">بَا</div>
      </div>
    </div>
    <div class="right-kids">
      <div class="kids-badge">🧒 Khusus Anak Usia 3–12 Tahun</div>
      <div class="kids-h">Learning Qur'an</div>
      <div class="kids-sub">Media Pembelajaran Digital Menulis Huruf Hijaiyah yang Interaktif &amp; Menyenangkan</div>
      <div class="k-grid">
        <div class="k-card" id="kc1"><div class="k-e">✏️</div><div class="k-t">Tracing Huruf</div><div class="k-s">Menulis dasar &amp; huruf sambung</div></div>
        <div class="k-card" id="kc2"><div class="k-e">📖</div><div class="k-t">Kata &amp; Ayat Pendek</div><div class="k-s">Belajar bertahap sesuai usia anak</div></div>
        <div class="k-card" id="kc3"><div class="k-e">🕌</div><div class="k-t">Waktu Sholat</div><div class="k-s">Pengenalan jadwal sholat harian</div></div>
        <div class="k-card" id="kc4"><div class="k-e">⭐</div><div class="k-t">Skor Progress</div><div class="k-s">Motivasi belajar anak &amp; pantauan orang tua</div></div>
      </div>
      <div class="auth-kids">
        <div><div style="font-size:18px;font-weight:800;color:#0F172A;">Shofiyyah Awwalur Rohmah</div><div style="font-size:13.5px;font-weight:600;color:#64748B;">FMIPA Universitas Negeri Malang · Flutter / React Native</div></div>
        <div style="padding:8px 16px;border-radius:12px;background:#0EA5E9;color:#fff;font-weight:800;font-size:13px;">Kids App</div>
      </div>
    </div>
  </div>
  <div class="lockup" id="lockup">
    <div class="cl-b">12 / 13 · UKM ASC DAQ 2026</div>
    <div class="cl-t">Learning Qur'an</div>
    <div class="cl-tg">Media Pembelajaran Digital Menulis Huruf Hijaiyah untuk Anak Usia 3–12 Tahun</div>
    <div class="cl-cr">Karya <b>Shofiyyah Awwalur Rohmah</b></div>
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
  el('playStage').style.opacity = (1 - wLock).toFixed(4);

  const vpIn = easeOutCubic(prog(t, 0.05, 0.55));
  el('vidPlay').style.transform = `translateY(${{((1-vpIn)*32).toFixed(1)}}px) rotateY(${{(6 - vpIn*3 + Math.sin(t*1.4)*1.5).toFixed(2)}}deg)`;

  [0.65, 1.15, 1.65, 2.15].forEach((ft, i) => {{
    const p = easeOutBack(prog(t, ft, ft+0.34));
    el('kc'+(i+1)).style.opacity = clamp(prog(t, ft, ft+0.16)).toFixed(3);
    el('kc'+(i+1)).style.transform = `scale(${{(0.90+0.10*p).toFixed(4)}})`;
  }});

  el('lockup').style.opacity = wLock.toFixed(4);
  el('lockup').style.transform = `scale(${{(0.94 + 0.06*easeOutCubic(prog(t,5.56,5.96))).toFixed(4)}})`;
}};
</script></body></html>"""
    with open(os.path.join(OUT_DIR, "12_learningquran_show.html"), "w", encoding="utf-8") as f:
        f.write(html)


def write_13_rizcycle():
    # Gaya D2: Centered Crisp Smartphone (isolated center 344x690) flanked symmetrically by Circular Eco-Loop Orbit Cards!
    html = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8" />
<title>Rizcycle — 16:9 Eco-Circular Showcase</title>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #F1FAF4; font-family: 'Plus Jakarta Sans', system-ui, sans-serif; color: #0E291A; }}
  .stage {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; background: linear-gradient(135deg, #F1FAF4 0%, #E3F7EA 50%, #ECFEFF 100%); }}
  .blob {{ position: absolute; border-radius: 50%; filter: blur(95px); pointer-events: none; }}
  .b1 {{ width: 780px; height: 780px; background: rgba(34, 197, 94, 0.22); top: -180px; right: -100px; }}
  .b2 {{ width: 680px; height: 680px; background: rgba(20, 184, 166, 0.18); bottom: -200px; left: -120px; }}

  .topbar {{ position: absolute; top: 34px; left: 88px; right: 88px; height: 42px; display: flex; align-items: center; justify-content: space-between; z-index: 40; }}
  .tb-pill {{ display: inline-flex; align-items: center; gap: 10px; padding: 8px 18px; border-radius: 999px; background: rgba(255,255,255,0.92); border: 1.5px solid rgba(22,163,74,0.22); font-size: 14px; font-weight: 800; color: #166534; text-transform: uppercase; letter-spacing: 0.04em; }}
  .tb-dot {{ width: 9px; height: 9px; border-radius: 50%; background: #16A34A; }}
  .tb-right {{ display: flex; align-items: center; gap: 16px; font-size: 15px; font-weight: 700; color: #475569; }}
  .progress-track {{ width: 145px; height: 7px; border-radius: 999px; background: rgba(22,163,74,0.12); overflow: hidden; }}
  .progress-fill {{ height: 100%; width: 0%; border-radius: 999px; background: linear-gradient(90deg, #16A34A, #0D9488); }}

  /* Top Headline Strip */
  .top-eco {{ position: absolute; top: 92px; left: 0; right: 0; text-align: center; z-index: 30; }}
  .eco-title {{ font-size: 52px; font-weight: 800; letter-spacing: -0.04em; color: #14532D; line-height: 1; }}
  .eco-sub {{ font-size: 19px; font-weight: 600; color: #15803D; margin-top: 6px; }}

  /* Centered Orbit Ring + Phone */
  .eco-ring {{ position: absolute; left: 50%; top: 58%; width: 820px; height: 820px; margin-left: -410px; margin-top: -410px; border-radius: 50%; border: 2px dashed rgba(22, 163, 74, 0.22); pointer-events: none; }}
  .phone-center {{
    position: absolute; left: 50%; top: 58%; width: 368px; height: 714px; margin-left: -184px; margin-top: -357px;
    border-radius: 48px; background: linear-gradient(155deg, #1E293B, #0B1120); padding: 12px;
    box-shadow: 0 38px 84px rgba(20, 83, 45, 0.26), 0 0 0 2px rgba(255,255,255,0.45);
    z-index: 35;
  }}
  .phone-sc {{ width: 100%; height: 100%; border-radius: 38px; overflow: hidden; background: #fff; }}
  .phone-sc canvas {{ width: 100%; height: 100%; display: block; object-fit: cover; }}

  /* 4 Symmetric Flanking Cards + Author Footer Bar */
  .eco-card {{
    position: absolute; width: 495px;
    background: rgba(255,255,255,0.95); border: 1.5px solid #BBF7D0; border-radius: 26px;
    padding: 24px 28px; box-shadow: 0 20px 44px rgba(20,83,45,0.08); z-index: 30;
  }}
  .ec-tl {{ left: 96px; top: 235px; }}
  .ec-bl {{ left: 96px; top: 530px; }}
  .ec-tr {{ right: 96px; top: 235px; }}
  .ec-br {{ right: 96px; top: 530px; }}
  .ec-h {{ display: flex; align-items: center; gap: 14px; margin-bottom: 10px; }}
  .ec-ico {{ width: 48px; height: 48px; border-radius: 15px; background: linear-gradient(135deg, #22C55E, #0D9488); color: #fff; font-size: 22px; display: flex; align-items: center; justify-content: center; }}
  .ec-t {{ font-size: 22px; font-weight: 800; color: #14532D; }}
  .ec-p {{ font-size: 15px; line-height: 1.45; color: #475569; font-weight: 500; }}

  .bottom-auth {{ position: absolute; bottom: 40px; left: 96px; padding: 14px 22px; border-radius: 18px; background: rgba(255,255,255,0.94); border: 1.5px solid #BBF7D0; font-size: 16px; font-weight: 800; color: #14532D; z-index: 30; }}

  .lockup {{ position: absolute; inset: 0; z-index: 60; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; background: radial-gradient(circle, rgba(241,250,244,0.97), rgba(227,247,234,0.99)); pointer-events: none; }}
  .cl-b {{ padding: 10px 22px; border-radius: 999px; background: #DCFCE7; color: #166534; font-size: 16px; font-weight: 800; margin-bottom: 20px; }}
  .cl-t {{ font-size: 76px; font-weight: 800; letter-spacing: -0.04em; color: #14532D; margin-bottom: 14px; }}
  .cl-tg {{ font-size: 27px; font-weight: 700; color: #0D9488; margin-bottom: 14px; max-width: 920px; }}
  .cl-cr {{ font-size: 20px; font-weight: 600; color: #475569; }}
  .curtain {{ position: absolute; inset: 0; background: #F1FAF4; z-index: 80; pointer-events: none; }}
</style></head>
<body>
<div class="stage">
  <div class="blob b1"></div><div class="blob b2"></div>
  <div class="topbar" id="topbar">
    <div class="tb-pill"><span class="tb-dot"></span> UKM ASC DAQ 2026 · SMART CIRCULAR WASTE MANAGEMENT</div>
    <div class="tb-right"><span>13 / 13 · Rizcycle</span><div class="progress-track"><div class="progress-fill" id="topProgress"></div></div></div>
  </div>
  <div class="top-eco" id="topEco">
    <div class="eco-title">Rizcycle</div>
    <div class="eco-sub">Smart Circular Waste Management Berbasis AI untuk Limbah Elektronik &amp; Makanan</div>
  </div>
  <div class="eco-ring" id="ecoRing"></div>
  <div class="phone-center" id="phoneCenter"><div class="phone-sc"><canvas id="vidCv" width="344" height="690"></canvas></div></div>

  <div class="eco-card ec-tl" id="ec1"><div class="ec-h"><div class="ec-ico">📸</div><div class="ec-t">AI Waste Scanner</div></div><div class="ec-p">Memindai limbah elektronik &amp; sisa makanan secara otomatis berbasis kamera AI.</div></div>
  <div class="eco-card ec-tr" id="ec2"><div class="ec-h"><div class="ec-ico">📍</div><div class="ec-t">GPS Pickup Tracking</div></div><div class="ec-p">Melacak penjemputan limbah daur ulang menuju bank sampah atau titik mitra.</div></div>
  <div class="eco-card ec-bl" id="ec3"><div class="ec-h"><div class="ec-ico">🌿</div><div class="ec-t">Eco Points &amp; Green Level</div></div><div class="ec-p">Mengubah setiap aksi daur ulang menjadi poin hadiah &amp; peningkatan level hijau.</div></div>
  <div class="eco-card ec-br" id="ec4"><div class="ec-h"><div class="ec-ico">♻️</div><div class="ec-t">Circular Marketplace</div></div><div class="ec-p">Menghubungkan produk daur ulang &amp; Education Center dengan Flutter + Firebase.</div></div>

  <div class="bottom-auth" id="bottomAuth">👤 Citra Nurmagumita Sani · FEB UM</div>

  <div class="lockup" id="lockup">
    <div class="cl-b">13 / 13 · UKM ASC DAQ 2026</div>
    <div class="cl-t">Rizcycle</div>
    <div class="cl-tg">Smart Circular Waste Management Berbasis AI untuk Pengelolaan Limbah Elektronik &amp; Makanan</div>
    <div class="cl-cr">Karya <b>Citra Nurmagumita Sani</b></div>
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
  el('topEco').style.opacity = (easeOutCubic(prog(t,0.10,0.44)) * (1 - wLock)).toFixed(4);
  el('bottomAuth').style.opacity = (easeOutCubic(prog(t,0.30,0.65)) * (1 - wLock)).toFixed(4);
  el('ecoRing').style.opacity = (1 - wLock).toFixed(4);
  el('ecoRing').style.transform = `rotate(${{(t * 14).toFixed(1)}}deg)`;

  const pIn = easeOutCubic(prog(t, 0.05, 0.55));
  el('phoneCenter').style.opacity = (1 - wLock).toFixed(4);
  el('phoneCenter').style.transform = `translateY(${{((1-pIn)*36).toFixed(1)}}px) scale(${{(0.93+0.07*pIn).toFixed(4)}})`;

  [0.60, 1.45, 2.30, 3.15].forEach((ft, i) => {{
    const p = easeOutBack(prog(t, ft, ft+0.34));
    const card = el('ec'+(i+1));
    card.style.opacity = (clamp(prog(t, ft, ft+0.16)) * (1 - wLock)).toFixed(3);
    card.style.transform = `scale(${{(0.92+0.08*p).toFixed(4)}})`;
  }});

  el('lockup').style.opacity = wLock.toFixed(4);
  el('lockup').style.transform = `scale(${{(0.94 + 0.06*easeOutCubic(prog(t,5.56,5.96))).toFixed(4)}})`;
}};
</script></body></html>"""
    with open(os.path.join(OUT_DIR, "13_rizcycle_show.html"), "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    write_10_fiqihpedia()
    write_11_khatin()
    write_12_learningquran()
    write_13_rizcycle()
    print("Generated 10-13 App HTML scenes.")
