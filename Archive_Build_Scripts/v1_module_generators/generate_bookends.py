import os

OUT_DIR = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9"

EASING_COMMON = """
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


def write_00_opening():
    html = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8" />
<title>Opening — UKM ASC DAQ 2026 Recap</title>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #0B121E; font-family: 'Plus Jakarta Sans', system-ui, sans-serif; color: #FFFFFF; }}
  .stage {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; }}

  /* Phase 1 Dark Tech Search Backdrop (0.00 - 2.65s) */
  .dark-bg {{
    position: absolute; inset: 0;
    background: radial-gradient(circle at 50% 48%, #132238 0%, #090E17 75%);
    display: flex; flex-direction: column; align-items: center; justify-content: center;
    z-index: 30;
  }}
  .chev-row {{ display: flex; flex-direction: column; align-items: center; gap: 6px; margin: 18px 0; opacity: 0.45; }}
  .chev {{ width: 22px; height: 22px; border-right: 3px solid #34D399; border-bottom: 3px solid #34D399; transform: rotate(45deg); }}

  .search-pill {{
    height: 92px; border-radius: 999px;
    background: rgba(255, 255, 255, 0.96);
    box-shadow: 0 28px 70px rgba(16, 185, 129, 0.25), 0 0 0 6px rgba(52, 211, 153, 0.16);
    display: flex; align-items: center; justify-content: space-between;
    padding: 0 18px 0 34px; overflow: hidden;
    position: relative;
  }}
  .search-txt {{
    font-size: 36px; font-weight: 800; color: #0F172A; letter-spacing: -0.02em; white-space: nowrap;
  }}
  .type-bar {{ display: inline-block; width: 3.5px; height: 38px; background: #10B981; vertical-align: middle; margin-left: 4px; }}
  .search-btn {{
    width: 62px; height: 62px; border-radius: 50%;
    background: linear-gradient(135deg, #10B981, #059669);
    display: flex; align-items: center; justify-content: center; flex-shrink: 0;
    box-shadow: 0 8px 20px rgba(16, 185, 129, 0.35);
  }}
  .cursor-svg {{ position: absolute; width: 38px; height: 38px; z-index: 50; filter: drop-shadow(0 6px 12px rgba(0,0,0,0.4)); }}

  /* Phase 2 Light Flash + Unified 3-Column Bento Reveal (2.55 - 6.00s) */
  .light-hero {{
    position: absolute; inset: 0;
    background: linear-gradient(135deg, #FAFBF6 0%, #EFF8F3 52%, #FFFBF2 100%);
    color: #0F172A; z-index: 20;
    padding: 64px 88px; display: flex; flex-direction: column; justify-content: space-between;
  }}
  .lh-top {{ display: flex; justify-content: space-between; align-items: center; }}
  .lh-pill {{ padding: 10px 22px; border-radius: 999px; background: #DCFCE7; color: #166534; font-size: 15px; font-weight: 800; letter-spacing: 0.05em; }}
  .lh-grid {{ display: grid; grid-template-columns: 0.85fr 1.35fr 0.95fr; gap: 36px; align-items: center; flex: 1; }}

  .bento-col-card {{
    background: rgba(255, 255, 255, 0.94); border: 1.5px solid #D1FAE5; border-radius: 30px;
    padding: 32px; box-shadow: 0 24px 54px rgba(15, 23, 42, 0.06);
  }}
  .strategy-tag {{ font-size: 13px; font-weight: 800; color: #059669; text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 10px; }}
  .strategy-h {{ font-size: 32px; font-weight: 800; line-height: 1.15; color: #0F172A; margin-bottom: 14px; }}
  .strat-pills {{ display: flex; flex-wrap: wrap; gap: 8px; }}
  .sp-chip {{ padding: 8px 14px; border-radius: 12px; background: #F0FDF4; border: 1px solid #BBF7D0; font-size: 13.5px; font-weight: 700; color: #166534; }}

  .kinetic-center {{ text-align: center; display: flex; flex-direction: column; align-items: center; justify-content: center; }}
  .kc-sub {{ font-size: 20px; font-weight: 700; color: #059669; letter-spacing: 0.06em; text-transform: uppercase; margin-bottom: 18px; }}
  .kc-word {{
    font-size: 76px; font-weight: 800; letter-spacing: -0.04em; line-height: 1.05;
    color: #0F172A; min-height: 168px; display: flex; align-items: center; justify-content: center;
  }}
  .kc-highlight {{ color: #10B981; }}
  .kc-count {{ margin-top: 16px; padding: 10px 24px; border-radius: 999px; background: #0F172A; color: #FFFFFF; font-size: 18px; font-weight: 800; }}

  .proj-grid {{ display: flex; flex-wrap: wrap; gap: 9px; margin-top: 14px; }}
  .pj {{ padding: 8px 14px; border-radius: 12px; background: #F8FAFC; border: 1.5px solid #E2E8F0; font-size: 14px; font-weight: 800; color: #1E293B; }}
  .pj.hi {{ background: #10B981; border-color: #10B981; color: #FFFFFF; }}

  .flash-overlay {{ position: absolute; inset: 0; background: #FFFFFF; z-index: 70; pointer-events: none; }}
  .exit-curtain {{ position: absolute; inset: 0; background: #FAFBF6; z-index: 80; pointer-events: none; }}
</style></head>
<body>
<div class="stage">
  <!-- Phase 2 Light Hero Reveal -->
  <div class="light-hero" id="lightHero">
    <div class="lh-top">
      <div class="lh-pill">UKM ASC UNIVERSITAS NEGERI MALANG</div>
      <div style="font-size:16px; font-weight:800; color:#475569;">@daq_asc_um · Showreel 16:9</div>
    </div>

    <div class="lh-grid">
      <!-- Strategy Bento Card -->
      <div class="bento-col-card" id="stratCard">
        <div class="strategy-tag">STRATEGY &amp; INOVASI</div>
        <div class="strategy-h">Dari Ide Kelas Menjadi Karya Nyata</div>
        <div style="font-size:15px;color:#475569;font-weight:500;line-height:1.5;margin-bottom:18px;">
          Rekayasa desain aplikasi &amp; web Islami selama satu periode pembinaan.
        </div>
        <div class="strat-pills">
          <div class="sp-chip">Web Platform</div>
          <div class="sp-chip">Mobile App</div>
          <div class="sp-chip">Speech AI</div>
          <div class="sp-chip">Qur'an &amp; Fiqih</div>
          <div class="sp-chip">Social Impact</div>
        </div>
      </div>

      <!-- Center Kinetic Typography -->
      <div class="kinetic-center" id="kinCenter">
        <div class="kc-sub">PEMBINAAN DESAIN APLIKASI AL-QUR'AN</div>
        <div class="kc-word" id="kcWord">Recap Ide-Ide DAQ</div>
        <div class="kc-count">13 Karya Web &amp; Aplikasi · 2026</div>
      </div>

      <!-- Portfolio Grid Card -->
      <div class="bento-col-card" id="projCard">
        <div class="strategy-tag">PROJECTS (01–13)</div>
        <div style="font-size:24px;font-weight:800;color:#0F172A;">Portofolio Satu Periode</div>
        <div class="proj-grid" id="projGrid">
          <div class="pj hi">HARFI</div><div class="pj">DAQDaily</div><div class="pj">QalbuCare</div>
          <div class="pj">Ritun</div><div class="pj">DZIKR</div><div class="pj">Al Mumtazah</div>
          <div class="pj">HIFZFLOW</div><div class="pj">Baitul-Amanah</div><div class="pj">Atsar</div>
          <div class="pj">Fiqih Pedia</div><div class="pj">KHATIN</div><div class="pj">Learning Qur'an</div>
          <div class="pj">Rizcycle</div>
        </div>
      </div>
    </div>

    <div style="text-align:center;font-size:15px;font-weight:700;color:#64748B;">Memulai Recap Showcase → 01 / 13</div>
  </div>

  <!-- Phase 1 Dark Tech Search Bar Layer -->
  <div class="dark-bg" id="darkBg">
    <div class="chev-row" id="chevTop"><div class="chev"></div><div class="chev" style="opacity:0.6"></div></div>
    <div class="search-pill" id="searchPill" style="width:92px;">
      <div class="search-txt" id="searchTxt"></div>
      <div class="search-btn" id="searchBtn">
        <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.8" stroke-linecap="round">
          <circle cx="11" cy="11" r="7"></circle><line x1="16.5" y1="16.5" x2="21" y2="21"></line>
        </svg>
      </div>
    </div>
    <div class="chev-row" id="chevBot"><div class="chev" style="transform:rotate(-135deg);opacity:0.6"></div><div class="chev" style="transform:rotate(-135deg)"></div></div>
    <svg class="cursor-svg" id="cursorSvg" viewBox="0 0 28 28">
      <path d="M4 3 L23 14 L14 16.5 L10.5 25 Z" fill="#FFFFFF" stroke="#0F172A" stroke-width="2" stroke-linejoin="round"/>
    </svg>
  </div>

  <div class="flash-overlay" id="flashOverlay"></div>
  <div class="exit-curtain" id="exitCurtain"></div>
</div>
<script>
const SEARCH_STR = "UKM ASC DAQ 2026";
{EASING_COMMON}
window.renderFrame = function(fidx, t) {{
  // Phase 1: 0.00 - 2.60 | Flash Cut: 2.52 - 2.82 | Phase 2 Hero: 2.60 - 6.00
  const expandP = easeOutBack(prog(t, 0.22, 0.92));
  const pillW = 92 + expandP * 760;
  el('searchPill').style.width = `${{pillW.toFixed(1)}}px`;
  el('searchPill').style.transform = `scale(${{(0.6 + 0.4 * easeOutBack(prog(t, 0.0, 0.35))).toFixed(3)}})`;

  const chOp = clamp(prog(t, 0.50, 0.95)) * (1 - clamp(prog(t, 2.30, 2.55)));
  el('chevTop').style.opacity = chOp;
  el('chevBot').style.opacity = chOp;
  el('chevTop').style.transform = `translateY(${{(Math.sin(t*5)*6).toFixed(1)}}px)`;
  el('chevBot').style.transform = `translateY(${{(-Math.sin(t*5)*6).toFixed(1)}}px)`;

  // Typewriter "UKM ASC DAQ 2026" (0.95 - 2.00s)
  const chars = Math.floor(prog(t, 0.95, 2.00) * SEARCH_STR.length);
  const caret = (t >= 0.92 && t < 2.25 && Math.floor(t*7)%2===0) ? '<span class="type-bar"></span>' : '';
  el('searchTxt').innerHTML = SEARCH_STR.slice(0, chars) + caret;

  // Cursor glide onto search icon (1.75 -> 2.20s, click at 2.22s!)
  const cm = easeInOutCubic(prog(t, 1.72, 2.18));
  el('cursorSvg').style.opacity = (clamp(prog(t,1.65,1.88)) * (1 - clamp(prog(t,2.40,2.55)))).toFixed(3);
  el('cursorSvg').style.left = `${{(1420 - cm * 98).toFixed(1)}}px`;
  el('cursorSvg').style.top = `${{(650 - cm * 112).toFixed(1)}}px`;
  const clickB = (t >= 2.18 && t <= 2.34) ? Math.sin(prog(t, 2.18, 2.34)*Math.PI) : 0;
  el('searchBtn').style.transform = `scale(${{(1 - 0.16*clickB).toFixed(3)}})`;

  // Clean White-Mint Luminous Flash Transition (2.42 - 2.86s)
  const showLight = t >= 2.60;
  el('darkBg').style.opacity = showLight ? '0' : '1';
  let fl = 0;
  if (t >= 2.40 && t < 2.60) fl = easeInOutCubic(prog(t, 2.40, 2.60));
  else if (t >= 2.60 && t <= 2.90) fl = 1 - easeOutCubic(prog(t, 2.60, 2.90));
  el('flashOverlay').style.opacity = fl.toFixed(4);

  // Phase 2 Kinetic Hero Reveal (2.60 - 6.00s)
  el('lightHero').style.opacity = showLight ? '1' : '0';
  const hIn = easeOutCubic(prog(t, 2.64, 3.12));
  el('stratCard').style.transform = `translateX(${{((1-hIn)*-55).toFixed(1)}}px)`;
  el('projCard').style.transform = `translateX(${{((1-hIn)*55).toFixed(1)}}px)`;
  el('kinCenter').style.transform = `scale(${{(0.90+0.10*hIn).toFixed(4)}})`;

  // Kinetic Center Headline Cycle:
  if (t < 3.65) {{
    el('kcWord').innerHTML = 'Recap Ide-Ide <span class="kc-highlight">&nbsp;DAQ</span>';
  }} else if (t < 4.55) {{
    el('kcWord').innerHTML = 'Satu Periode';
  }} else {{
    el('kcWord').innerHTML = '<span class="kc-highlight">2026</span>&nbsp;·&nbsp;UKM ASC UM';
  }}

  // Gentle exit curtain at end of Opening (5.72 - 6.00s) for seamless blend into #01 HARFI
  el('exitCurtain').style.opacity = (t > 5.72) ? easeInOutCubic(prog(t, 5.72, 6.00)).toFixed(4) : '0';
}};
</script></body></html>"""
    with open(os.path.join(OUT_DIR, "00_opening_show.html"), "w", encoding="utf-8") as f:
        f.write(html)


def write_14_closing_cta():
    html = f"""<!DOCTYPE html>
<html lang="id"><head><meta charset="utf-8" />
<title>Closing &amp; CTA — Pembinaan DAQ UKM ASC UM 2026</title>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #F5F9FD; font-family: 'Plus Jakarta Sans', system-ui, sans-serif; color: #0F172A; }}
  .stage {{ position: relative; width: 1920px; height: 1080px; overflow: hidden; background: linear-gradient(135deg, #F7FAFD 0%, #EFF6FF 48%, #F0FDF9 100%); }}
  .blob {{ position: absolute; border-radius: 50%; filter: blur(95px); pointer-events: none; }}
  .b1 {{ width: 780px; height: 780px; background: rgba(37, 99, 235, 0.16); top: -200px; right: -120px; }}
  .b2 {{ width: 700px; height: 700px; background: rgba(16, 185, 129, 0.16); bottom: -220px; left: -120px; }}

  /* Scene A (0.00 - 2.60s): 13 Karya Unification -> Pass the baton to New Cohort */
  .unify-wrap {{ position: absolute; inset: 0; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; padding: 0 140px; z-index: 35; }}
  .uw-pill {{ padding: 10px 22px; border-radius: 999px; background: #DBEAFE; color: #1E40AF; font-size: 16px; font-weight: 800; letter-spacing: 0.05em; margin-bottom: 22px; }}
  .uw-h {{ font-size: 68px; font-weight: 800; letter-spacing: -0.04em; line-height: 1.08; color: #0F172A; margin-bottom: 18px; }}
  .uw-h span {{ color: #2563EB; }}
  .uw-sub {{ font-size: 26px; font-weight: 600; color: #475569; max-width: 960px; }}

  /* Scene B (2.40 - 10.00s): Unified Split Editorial + Interactive CTA Hub */
  .cta-stage {{ position: absolute; inset: 70px 88px 66px 88px; display: flex; align-items: center; gap: 58px; z-index: 40; }}

  .left-edit {{ width: 770px; flex-shrink: 0; display: flex; flex-direction: column; gap: 22px; }}
  .org-row {{ display: flex; align-items: center; gap: 16px; }}
  .asc-badge {{ width: 58px; height: 58px; border-radius: 18px; background: linear-gradient(135deg, #2563EB, #1D4ED8); color: #fff; font-weight: 800; font-size: 19px; display: flex; align-items: center; justify-content: center; box-shadow: 0 14px 28px rgba(37,99,235,0.28); }}
  .org-txt {{ font-size: 20px; font-weight: 800; color: #1E3A8A; }}

  /* Animated Line-Draw Frame around Pembinaan Rutin Banner */
  .rutin-box {{
    position: relative; background: #FFFFFF; border-radius: 26px; padding: 26px 30px;
    box-shadow: 0 22px 48px rgba(30, 58, 138, 0.08);
  }}
  .line-svg {{ position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }}
  .rutin-title {{ font-size: 30px; font-weight: 800; color: #1D4ED8; margin-bottom: 14px; }}
  .main-cta-h {{ font-size: 46px; font-weight: 800; letter-spacing: -0.03em; color: #0F172A; line-height: 1.08; margin-bottom: 8px; }}

  .sched-stack {{ display: flex; flex-direction: column; gap: 12px; margin-top: 14px; }}
  .sch-pill {{
    display: flex; align-items: center; gap: 14px;
    background: #F8FAFC; border: 1.5px solid #DBEAFE; border-radius: 16px;
    padding: 13px 18px; font-size: 20px; font-weight: 800; color: #0F172A;
  }}
  .sch-addr {{ font-size: 14.5px; font-weight: 600; color: #475569; line-height: 1.45; margin-top: 4px; }}

  /* Right Interactive Card Hub (Clean Institutional Blue + DAQ Mascot/Building Vector + Contacts!) */
  .right-hub {{
    flex: 1; height: 810px;
    background: #FFFFFF; border-radius: 32px; border: 1.5px solid rgba(37, 99, 235, 0.16);
    box-shadow: 0 36px 82px rgba(15, 23, 42, 0.10);
    overflow: hidden; display: flex; flex-direction: column;
  }}
  .rh-chrome {{ height: 48px; background: #F8FAFC; border-bottom: 1.5px solid #E2E8F0; display: flex; align-items: center; justify-content: space-between; padding: 0 22px; }}
  .rh-body {{ flex: 1; padding: 34px 38px; display: flex; flex-direction: column; justify-content: space-between; background: linear-gradient(180deg, #FFFFFF 0%, #F0F7FF 100%); }}

  .ig-banner {{
    background: linear-gradient(135deg, #1E40AF 0%, #2563EB 55%, #0D9488 100%);
    border-radius: 24px; padding: 26px 30px; color: #FFFFFF;
    display: flex; align-items: center; justify-content: space-between;
    box-shadow: 0 20px 44px rgba(37, 99, 235, 0.24);
  }}
  .ig-handle {{ font-size: 32px; font-weight: 800; letter-spacing: -0.02em; }}

  /* Flat Vector Illustration Row (Clean Mosque/Campus Silhouette + 4 Fokus Pembinaan) */
  .pillars-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }}
  .pil-box {{
    background: #FFFFFF; border: 1.5px solid #DBEAFE; border-radius: 20px; padding: 18px 20px;
    box-shadow: 0 10px 22px rgba(37,99,235,0.05);
  }}
  .pil-t {{ font-size: 18px; font-weight: 800; color: #1E3A8A; margin-bottom: 3px; }}
  .pil-s {{ font-size: 13.5px; color: #64748B; font-weight: 600; }}

  /* Contacts Row */
  .cp-row {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
  .cp-card {{
    background: #ECFDF5; border: 2px solid #A7F3D0; border-radius: 20px; padding: 18px 22px;
    display: flex; align-items: center; gap: 14px;
  }}
  .cp-card.lit {{ background: #059669; border-color: #059669; color: #FFFFFF; box-shadow: 0 14px 30px rgba(5,150,105,0.28); }}
  .cp-num {{ font-size: 21px; font-weight: 800; }}
  .cp-nm {{ font-size: 14px; font-weight: 700; opacity: 0.85; }}

  .curtain {{ position: absolute; inset: 0; background: #F5F9FD; z-index: 90; pointer-events: none; }}
</style></head>
<body>
<div class="stage">
  <div class="blob b1"></div><div class="blob b2"></div>

  <!-- SCENE A: Bridge from 13 Projects Recap -> Closing CTA -->
  <div class="unify-wrap" id="unifyWrap">
    <div class="uw-pill">13 KARYA INOVATIF · SATU PERIODE 2026</div>
    <div class="uw-h">Dari Ide Menjadi <span>Karya Nyata</span></div>
    <div class="uw-sub">Sekarang giliranmu berkarya bersama Pembinaan Desain Aplikasi Al-Qur'an (DAQ) Universitas Negeri Malang!</div>
  </div>

  <!-- SCENE B: Seamless Split Closing & CTA Hub -->
  <div class="cta-stage" id="ctaStage">
    <div class="left-edit">
      <div class="org-row">
        <div class="asc-badge">DAQ</div>
        <div>
          <div class="org-txt">Pembinaan DAQ UKM ASC UM 2026</div>
          <div style="font-size:14px; font-weight:700; color:#64748B;">Instagram: @daq_asc_um</div>
        </div>
      </div>

      <div class="rutin-box" id="rutinBox">
        <svg class="line-svg" viewBox="0 0 770 460" preserveAspectRatio="none">
          <rect id="drawRect" x="3" y="3" width="764" height="454" rx="24" fill="none" stroke="#2563EB" stroke-width="4" stroke-dasharray="2500" stroke-dashoffset="2500"/>
        </svg>
        <div class="main-cta-h">Yuk Gabung Pembinaan!</div>
        <div class="rutin-title">📢 Pembinaan Rutin 📢</div>
        <div class="sched-stack">
          <div class="sch-pill" id="sp1">🗓️ Hari Rabu &amp; Jumat</div>
          <div class="sch-pill" id="sp2">📍 Masjid Al-Hikmah UM</div>
          <div class="sch-pill" id="sp3">🕰️ 15.45—17.00 WIB</div>
        </div>
      </div>

      <div class="sch-addr">
        📍 Kompleks Masjid Al-Hikmah Universitas Negeri Malang,<br>Jl. Semarang No. 5 Sumbersari, Malang 65145
      </div>
    </div>

    <div class="right-hub" id="rightHub">
      <div class="rh-chrome">
        <div style="display:flex;gap:8px;"><span style="width:12px;height:12px;border-radius:50%;background:#FF5F56"></span><span style="width:12px;height:12px;border-radius:50%;background:#FFBD2E"></span><span style="width:12px;height:12px;border-radius:50%;background:#27C93F"></span></div>
        <div style="font-size:13px;font-weight:700;color:#475569;">instagram.com/daq_asc_um · Pembinaan DAQ UKM ASC UM 2026</div>
      </div>
      <div class="rh-body">
        <div class="ig-banner">
          <div>
            <div style="font-size:13px;font-weight:800;color:#BFDBFE;letter-spacing:0.06em;">IKUTI INFORMASI RESMI KAMI</div>
            <div class="ig-handle">@daq_asc_um</div>
            <div style="font-size:15px;color:#E0F2FE;font-weight:600;margin-top:4px;">Karya Desain Aplikasi Al-Qur'an · UKM ASC UM</div>
          </div>
          <!-- Flat Vector Geometric Masjid Silhouette Icon -->
          <svg width="86" height="86" viewBox="0 0 80 80">
            <rect width="80" height="80" rx="22" fill="rgba(255,255,255,0.18)"/>
            <path d="M18 62 V38 C18 30 28 24 40 16 C52 24 62 30 62 38 V62 Z" fill="#FFFFFF"/>
            <path d="M33 62 V46 C33 41 47 41 47 46 V62 Z" fill="#2563EB"/>
            <circle cx="40" cy="11" r="3" fill="#FDE68A"/>
          </svg>
        </div>

        <div class="pillars-grid">
          <div class="pil-box"><div class="pil-t">🎨 UI/UX Desain Qur'ani</div><div class="pil-s">Riset masalah hingga prototipe siap lomba</div></div>
          <div class="pil-box"><div class="pil-t">💻 Web &amp; Mobile App</div><div class="pil-s">Dari ide kreatif menjadi produk nyata</div></div>
          <div class="pil-box"><div class="pil-t">🤖 AI &amp; Gamifikasi</div><div class="pil-s">Edukasi interaktif &amp; berdampak sosial</div></div>
          <div class="pil-box"><div class="pil-t">🏆 Delegasi MTQ UM</div><div class="pil-s">Siap bersaing di tingkat kampus &amp; nasional</div></div>
        </div>

        <div>
          <div style="font-size:14px;font-weight:800;color:#0F172A;margin-bottom:10px;text-transform:uppercase;letter-spacing:0.05em;">📞 Narahubung Pendaftaran &amp; Info:</div>
          <div class="cp-row">
            <div class="cp-card" id="cp1">
              <div style="font-size:28px;">💬</div>
              <div><div class="cp-num">085601182182</div><div class="cp-nm">Nabila</div></div>
            </div>
            <div class="cp-card" id="cp2">
              <div style="font-size:28px;">💬</div>
              <div><div class="cp-num">085895225116</div><div class="cp-nm">Citra</div></div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <div class="curtain" id="curtain"></div>
</div>
<script>
{EASING_COMMON}
window.renderFrame = function(fidx, t) {{
  let cOp = 0;
  if (t < 0.25) cOp = 1 - easeOutCubic(t / 0.25);
  else if (t > 9.45) cOp = easeInOutCubic((t - 9.45) / 0.55);
  el('curtain').style.opacity = cOp.toFixed(4);

  // Scene A (0.00 - 2.60) -> Scene B Split CTA (2.50 - 10.00)
  const wAB = easeInOutCubic(prog(t, 2.25, 2.75));
  el('unifyWrap').style.opacity = (1 - wAB).toFixed(4);
  el('unifyWrap').style.transform = `scale(${{(0.95 + 0.05*easeOutCubic(prog(t,0.05,0.65)) - 0.05*wAB).toFixed(4)}})`;

  el('ctaStage').style.opacity = wAB.toFixed(4);
  el('rightHub').style.transform = `translateY(${{((1-wAB)*40).toFixed(1)}}px)`;

  // Line draw border animation around Pembinaan Rutin box (2.75 - 4.05s)
  const ld = easeOutCubic(prog(t, 2.75, 4.10));
  el('drawRect').setAttribute('stroke-dashoffset', (2500 * (1 - ld)).toFixed(1));

  // Schedule pills pop (3.20, 3.60, 4.00s)
  [3.20, 3.60, 4.00].forEach((pt, idx) => {{
    const p = easeOutBack(prog(t, pt, pt+0.32));
    const pel = el('sp' + (idx + 1));
    pel.style.opacity = clamp(prog(t, pt, pt+0.16)).toFixed(3);
    pel.style.transform = `translateX(${{((1-p)*-24).toFixed(1)}}px)`;
  }});

  // Contacts highlight pulse (6.20, 6.60s)
  el('cp1').classList.toggle('lit', t >= 6.20);
  el('cp2').classList.toggle('lit', t >= 6.60);
}};
</script></body></html>"""
    with open(os.path.join(OUT_DIR, "14_closing_cta_show.html"), "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    write_00_opening()
    write_14_closing_cta()
    print("Generated 00_opening & 14_closing_cta HTML scenes.")
