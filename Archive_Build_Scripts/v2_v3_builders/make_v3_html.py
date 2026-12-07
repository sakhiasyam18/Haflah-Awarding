import os

P = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9"
with open(os.path.join(P, "master_v2.html"), "r", encoding="utf-8") as f:
    src = f.read()

replacements = [
    ("<title>Recap DAQ UKM ASC UM 2026 — Master V2 (16:9)</title>",
     "<title>Recap DAQ UKM ASC UM 2026 — Master V3 (16:9)</title>"),
    ('<div><span class="badge">13 KARYA</span><span class="badge">WEB</span><span class="badge">MOBILE APP</span><span class="badge">AI</span></div>',
     '<div><span class="badge">15 KARYA</span><span class="badge">WEB</span><span class="badge">MOBILE APP</span><span class="badge">AI</span></div>'),
    ('<div id="gridHead" class="eyebrow abs" style="left:1346px;top:206px;">Projects · 01 — 13</div>',
     '<div id="gridHead" class="eyebrow abs" style="left:1346px;top:206px;">Projects · 01 — 15</div>'),
    ('<div class="eyebrow">Showcase · 06 Aplikasi</div>',
     '<div class="eyebrow">Showcase · 08 Aplikasi</div>'),
    ('        <div class="pil" style="flex:1;padding:22px 26px;border-radius:24px;background:#0b0d0f;border:1.5px solid rgba(255,255,255,0.08);"><div style="font-size:30px;font-weight:800;">🕌 Ibadah &amp; Hafalan</div><div style="font-size:18px;color:#9AA3AD;margin-top:6px;">Ritun · DZIKR</div></div>\n'
     '        <div class="pil" style="flex:1;padding:22px 26px;border-radius:24px;background:#0b0d0f;border:1.5px solid rgba(255,255,255,0.08);"><div style="font-size:30px;font-weight:800;">📖 Ilmu &amp; Kaligrafi</div><div style="font-size:18px;color:#9AA3AD;margin-top:6px;">Fiqih Pedia · KHATIN</div></div>\n'
     '        <div class="pil" style="flex:1;padding:22px 26px;border-radius:24px;background:#0b0d0f;border:1.5px solid rgba(255,255,255,0.08);"><div style="font-size:30px;font-weight:800;">🌱 Anak &amp; Lingkungan</div><div style="font-size:18px;color:#9AA3AD;margin-top:6px;">Learning Qur\'an · Rizcycle</div></div>',
     '        <div class="pil" style="flex:1;padding:22px 26px;border-radius:24px;background:#0b0d0f;border:1.5px solid rgba(255,255,255,0.08);"><div style="font-size:30px;font-weight:800;">🕌 Ibadah &amp; Tilawah</div><div style="font-size:17px;color:#9AA3AD;margin-top:6px;">Ritun · DZIKR · TARTILENS</div></div>\n'
     '        <div class="pil" style="flex:1;padding:22px 26px;border-radius:24px;background:#0b0d0f;border:1.5px solid rgba(255,255,255,0.08);"><div style="font-size:30px;font-weight:800;">📖 Ilmu &amp; Kaligrafi</div><div style="font-size:17px;color:#9AA3AD;margin-top:6px;">Fiqih Pedia · KHATIN · Learning</div></div>\n'
     '        <div class="pil" style="flex:1;padding:22px 26px;border-radius:24px;background:#0b0d0f;border:1.5px solid rgba(255,255,255,0.08);"><div style="font-size:30px;font-weight:800;">🤖 Visi AI &amp; Ekosistem</div><div style="font-size:17px;color:#9AA3AD;margin-top:6px;">ABSAR · Rizcycle</div></div>'),
    ('<div class="eyebrow" style="padding-left:52px;">Demo Aplikasi Mobile · 06 Layar</div>\n'
     '      <div id="mphClip" class="abs" style="left:0;right:0;top:92px;height:340px;overflow:hidden;"><div id="mphTrack" class="abs" style="left:0;top:0;height:340px;width:3000px;"></div></div>',
     '<div class="eyebrow" style="padding-left:52px;">Demo Aplikasi Mobile · 08 Layar</div>\n'
     '      <div id="mphClip" class="abs" style="left:0;right:0;top:92px;height:340px;overflow:hidden;"><div id="mphTrack" class="abs" style="left:0;top:0;height:340px;width:4000px;"></div></div>'),
    ('<div style="font-size:92px;font-weight:800;letter-spacing:-0.04em;line-height:1;margin-top:6px;text-shadow:0 8px 40px #000;"><span class="em">13</span> Karya · 2026</div>',
     '<div style="font-size:92px;font-weight:800;letter-spacing:-0.04em;line-height:1;margin-top:6px;text-shadow:0 8px 40px #000;"><span class="em">15</span> Karya · 2026</div>'),
    ("  {k:'rizcycle', n:'Rizcycle', tag:'Smart Circular Waste Management Berbasis AI', team:'Citra Nurmagumita Sani'},\n];\n"
     "const pad2 = n => String(n).padStart(2, '0');\n"
     "const WEB = [0,1,2,3,4,5,6];\n"
     "const APP = [7,8,9,10,11,12];\n"
     "const PHONE_FOR = {7:'ritun', 8:'dzikr', 9:'fiqih', 10:'khatin', 11:'learning', 12:'rizcycle'};",
     "  {k:'rizcycle', n:'Rizcycle', tag:'Smart Circular Waste Management Berbasis AI', team:'Citra Nurmagumita Sani'},\n"
     "  {k:'absar', n:'ABSAR', tag:'Aplikasi Pengenalan Wajah Berbasis AI untuk Presensi 1 Kamera', team:'Asyam Sakhi Maulana · Emil Mustafidul Walida Ismani'},\n"
     "  {k:'tartilens', n:'TARTILENS', tag:\"Pengenalan Ayat Al-Qur'an via Pemindaian Teks Arab\", team:'Amarsya Windy Nurdiana'},\n];\n"
     "const pad2 = n => String(n).padStart(2, '0');\n"
     "const WEB = [0,1,2,3,4,5,6];\n"
     "const APP = [7,8,9,10,11,12,13,14];\n"
     "const PHONE_FOR = {7:'ritun', 8:'dzikr', 9:'fiqih', 10:'khatin', 11:'learning', 12:'rizcycle', 13:'absar', 14:'tartilens'};"),
    ("  for (let i = 0; i < cells; i++) {\n"
     "    if (i < 13) gh += `<div class=\"tile\" id=\"tl${i}\"><img src=\"${imgA(PRODS[i].k)}\"></div>`;\n"
     "    else if (i === 13) gh += `<div class=\"tile stat\" id=\"tl13\"><div style=\"font-size:46px;font-weight:800;color:#10B981;line-height:1\">13</div><div style=\"font-size:13px;font-weight:800;letter-spacing:.14em;color:#9AA3AD;\">KARYA</div></div>`;\n"
     "    else gh += `<div class=\"tile stat\" id=\"tl14\"><div style=\"font-size:42px;font-weight:800;color:#fff;line-height:1\">2026</div><div style=\"font-size:13px;font-weight:800;letter-spacing:.14em;color:#10B981;\">PERIODE</div></div>`;\n"
     "  }",
     "  for (let i = 0; i < cells; i++) {\n"
     "    gh += `<div class=\"tile\" id=\"tl${i}\"><img src=\"${imgA(PRODS[i].k)}\"></div>`;\n"
     "  }"),
    ("[${pad2(j+1)}/06] · Mobile App &amp; AI · ${pad2(pi+1)}",
     "[${pad2(j+1)}/08] · Mobile App &amp; AI · ${pad2(pi+1)}"),
    ("const statAt = {3:['13','KARYA INOVATIF'], 12:['07 · 06','WEB · MOBILE APP'], 15:['2026','SATU PERIODE DAQ']};",
     "const statAt = {15:['15','KARYA · 2026']};"),
    ("const SC = [\n"
     "  ['s1', 0.0, 4.0, '', 'zoom'],\n"
     "  ['s2', 4.0, 9.0, 'zoom', 'spin'],\n"
     "  ['s3a', 9.0, 12.5, 'spin', 'flip'],\n"
     "  ['s3b', 12.5, 34.0, 'flip', 'tilt'],\n"
     "  ['s4a', 34.0, 42.0, 'tilt', 'spin'],\n"
     "  ['s4b', 42.0, 50.0, 'spin', 'flip'],\n"
     "  ['s4c', 50.0, 66.0, 'flip', 'zoom'],\n"
     "  ['s5a', 66.0, 75.0, 'zoom', 'spin'],\n"
     "  ['s5b', 75.0, 81.0, 'spin', 'zoom'],\n"
     "  ['s6', 81.0, 95.0, 'zoom', ''],\n"
     "];\n"
     "const BND = [4.0, 9.0, 12.5, 34.0, 42.0, 50.0, 66.0, 75.0, 81.0];\n"
     "const LIGHT = [[9.0, 12.5], [50.0, 66.0], [75.0, 81.0]];",
     "const SC = [\n"
     "  ['s1', 0.0, 4.0, '', 'zoom'],\n"
     "  ['s2', 4.0, 9.0, 'zoom', 'spin'],\n"
     "  ['s3a', 9.0, 12.5, 'spin', 'flip'],\n"
     "  ['s3b', 12.5, 34.0, 'flip', 'tilt'],\n"
     "  ['s4a', 34.0, 44.0, 'tilt', 'spin'],\n"
     "  ['s4b', 44.0, 52.0, 'spin', 'flip'],\n"
     "  ['s4c', 52.0, 73.0, 'flip', 'zoom'],\n"
     "  ['s5a', 73.0, 82.0, 'zoom', 'spin'],\n"
     "  ['s5b', 82.0, 88.0, 'spin', 'zoom'],\n"
     "  ['s6', 88.0, 102.0, 'zoom', ''],\n"
     "];\n"
     "const BND = [4.0, 9.0, 12.5, 34.0, 44.0, 52.0, 73.0, 82.0, 88.0];\n"
     "const LIGHT = [[9.0, 12.5], [52.0, 73.0], [82.0, 88.0]];"),
    ("  const pillW = 980 * g;",
     "  const pillW = 1040 * g;"),
    ("  const S = 'UKM ASC DAQ 2026';",
     "  const S = 'Pembinaan DAQ 2026';"),
    ("  const cm = easeInOutCubic(prog(t, 2.55, 3.10));\n  const cx = lerp(1780, 1548, cm), cy = lerp(940, 570, cm);",
     "  const cm = easeInOutCubic(prog(t, 2.55, 3.10));\n  const cx = lerp(1780, 1578, cm), cy = lerp(940, 570, cm);"),
    ("  [5.7, 'SATU PERIODE', '13 ide · web &amp; aplikasi Islami', 'Satu Periode Pembinaan'],\n"
     "  [6.6, '<span class=\"em\">2026</span>', 'UKM ASC Universitas Negeri Malang', 'Showcase 13 Karya'],",
     "  [5.7, 'SATU PERIODE', '15 ide · web &amp; aplikasi Islami', 'Satu Periode Pembinaan'],\n"
     "  [6.6, '<span class=\"em\">2026</span>', 'UKM ASC Universitas Negeri Malang', 'Showcase 15 Karya'],"),
    ("const lit = i < 13 && t > 5.0 && (act % 13) === i;",
     "const lit = i < 15 && t > 5.0 && (act % 15) === i;"),
    ("function u_s4a(t) {\n"
     "  const lt = t - 34.0;\n"
     "  const tx = lerp(900, -4000, easeInOutCubic(prog(t, 34.05, 41.95)) * 0.35 + prog(t, 34.05, 41.95) * 0.65);\n"
     "  $('trk').style.transform = `perspective(2600px) rotateX(58deg) rotateZ(-34deg) translate(${tx.toFixed(1)}px, ${(Math.sin(t * 1.2) * 14).toFixed(1)}px)`;\n"
     "  let near = 0, nd = 1e9;\n"
     "  for (let i = 0; i < 6; i++) {\n"
     "    const d = Math.abs(i * 700 + tx);\n"
     "    if (d < nd) { nd = d; near = i; }\n"
     "    const lit = clamp(1 - d / 430);\n"
     "    const e = $('tcd' + i);\n"
     "    e.style.transform = `scale(${(1 + 0.14 * lit).toFixed(3)})`;\n"
     "    e.style.borderColor = lit > 0.05 ? `rgba(16,185,129,${(0.4 + 0.6 * lit).toFixed(2)})` : 'rgba(255,255,255,0.12)';\n"
     "    e.style.boxShadow = lit > 0.05 ? `0 0 ${(20 + 40 * lit).toFixed(0)}px rgba(16,185,129,${(0.7 * lit).toFixed(2)}), 0 30px 60px rgba(0,0,0,0.8)` : '0 30px 60px rgba(0,0,0,0.8)';\n"
     "  }\n"
     "  const P = PRODS[APP[near]];\n"
     "  const cap = $('trkCap');\n"
     "  cap.innerHTML = `<div style=\"font-size:26px;font-weight:800;letter-spacing:.16em;color:#10B981;\">[${pad2(near+1)}/06] · ${pad2(APP[near]+1)}</div><div style=\"font-size:84px;font-weight:800;letter-spacing:-0.04em;line-height:1.05;\">${P.n}</div><div style=\"font-size:30px;font-weight:600;color:#C5CCD5;\">${P.tag}</div>`;\n"
     "  cap.style.opacity = (prog(t, 34.6, 35.0) * (nd < 380 ? 1 : 0.45)).toFixed(3);\n"
     "  $('trkTitle').style.opacity = (prog(t, 34.2, 34.6) * (1 - prog(t, 36.0, 36.6))).toFixed(3);\n"
     "}",
     "function u_s4a(t) {\n"
     "  const lt = t - 34.0;\n"
     "  const tx = lerp(900, -5400, easeInOutCubic(prog(t, 34.05, 43.95)) * 0.35 + prog(t, 34.05, 43.95) * 0.65);\n"
     "  $('trk').style.transform = `perspective(2600px) rotateX(58deg) rotateZ(-34deg) translate(${tx.toFixed(1)}px, ${(Math.sin(t * 1.2) * 14).toFixed(1)}px)`;\n"
     "  let near = 0, nd = 1e9;\n"
     "  for (let i = 0; i < 8; i++) {\n"
     "    const d = Math.abs(i * 700 + tx);\n"
     "    if (d < nd) { nd = d; near = i; }\n"
     "    const lit = clamp(1 - d / 430);\n"
     "    const e = $('tcd' + i);\n"
     "    e.style.transform = `scale(${(1 + 0.14 * lit).toFixed(3)})`;\n"
     "    e.style.borderColor = lit > 0.05 ? `rgba(16,185,129,${(0.4 + 0.6 * lit).toFixed(2)})` : 'rgba(255,255,255,0.12)';\n"
     "    e.style.boxShadow = lit > 0.05 ? `0 0 ${(20 + 40 * lit).toFixed(0)}px rgba(16,185,129,${(0.7 * lit).toFixed(2)}), 0 30px 60px rgba(0,0,0,0.8)` : '0 30px 60px rgba(0,0,0,0.8)';\n"
     "  }\n"
     "  const P = PRODS[APP[near]];\n"
     "  const cap = $('trkCap');\n"
     "  cap.innerHTML = `<div style=\"font-size:26px;font-weight:800;letter-spacing:.16em;color:#10B981;\">[${pad2(near+1)}/08] · ${pad2(APP[near]+1)}</div><div style=\"font-size:84px;font-weight:800;letter-spacing:-0.04em;line-height:1.05;\">${P.n}</div><div style=\"font-size:30px;font-weight:600;color:#C5CCD5;\">${P.tag}</div>`;\n"
     "  cap.style.opacity = (prog(t, 34.6, 35.0) * (nd < 380 ? 1 : 0.45)).toFixed(3);\n"
     "  $('trkTitle').style.opacity = (prog(t, 34.2, 34.6) * (1 - prog(t, 36.0, 36.6))).toFixed(3);\n"
     "}"),
    ("function u_s4b(t) {\n"
     "  const a = easeOutCubic(prog(t, 41.8, 42.8));\n"
     "  const b = easeOutCubic(prog(t, 42.0, 43.0));\n"
     "  $('tc1').style.transform = `perspective(2600px) rotateX(${(14 + Math.sin(t * 1.1) * 1.2).toFixed(2)}deg) rotateY(${(-16 + Math.sin(t * 0.8) * 1.5).toFixed(2)}deg) rotateZ(2deg) translate(${((1 - a) * -320).toFixed(1)}px, ${(Math.sin(t * 1.5) * 8).toFixed(1)}px)`;\n"
     "  $('tc2').style.transform = `perspective(2600px) rotateX(${(10 + Math.sin(t * 1.2) * 1.2).toFixed(2)}deg) rotateY(${(-12 + Math.sin(t * 0.9) * 1.5).toFixed(2)}deg) rotateZ(-1.5deg) translate(${((1 - b) * 360).toFixed(1)}px, ${(Math.sin(t * 1.4 + 1) * 8).toFixed(1)}px)`;\n"
     "  const on = t >= 43.4;\n"
     "  const tg = easeInOutCubic(prog(t, 43.4, 43.7));\n"
     "  $('tgKnob').style.left = (8 + 72 * tg) + 'px';\n"
     "  $('tgTrack').style.background = on ? '#10B981' : '#2a2e34';\n"
     "  $('tgTrack').style.boxShadow = on ? '0 0 40px rgba(16,185,129,0.8)' : 'none';\n"
     "  $('tgState').textContent = on ? 'ON' : 'OFF';\n"
     "  $('tgState').style.color = on ? '#10B981' : '#6B7580';\n"
     "  const x = -(((t - 42.0) * 190) % 1380);\n"
     "  $('mphTrack').style.transform = `translateX(${x.toFixed(1)}px)`;\n"
     "  document.querySelectorAll('.pil').forEach((e, i) => {\n"
     "    const p = prog(t, 43.6 + i * 0.25, 43.9 + i * 0.25);\n"
     "    e.style.opacity = (0.25 + 0.75 * p).toFixed(3);\n"
     "    e.style.borderColor = p > 0.99 ? 'rgba(16,185,129,0.55)' : 'rgba(255,255,255,0.08)';\n"
     "  });\n"
     "}\n\n"
     "function u_s4c(t) {\n"
     "  const lt = t - 50.3;\n"
     "  const k = clamp(Math.floor(lt / 2.55), 0, 5);\n"
     "  const frac = lt / 2.55 - k;\n"
     "  let f = k + (k < 5 ? easeInOutCubic(clamp((frac - 0.76) / 0.24)) : 0);\n"
     "  f = clamp(f, 0, 5);\n"
     "  const ein = easeOutCubic(prog(t, 49.8, 50.8));\n"
     "  for (let j = 0; j < 6; j++) {",
     "function u_s4b(t) {\n"
     "  const a = easeOutCubic(prog(t, 43.8, 44.8));\n"
     "  const b = easeOutCubic(prog(t, 44.0, 45.0));\n"
     "  $('tc1').style.transform = `perspective(2600px) rotateX(${(14 + Math.sin(t * 1.1) * 1.2).toFixed(2)}deg) rotateY(${(-16 + Math.sin(t * 0.8) * 1.5).toFixed(2)}deg) rotateZ(2deg) translate(${((1 - a) * -320).toFixed(1)}px, ${(Math.sin(t * 1.5) * 8).toFixed(1)}px)`;\n"
     "  $('tc2').style.transform = `perspective(2600px) rotateX(${(10 + Math.sin(t * 1.2) * 1.2).toFixed(2)}deg) rotateY(${(-12 + Math.sin(t * 0.9) * 1.5).toFixed(2)}deg) rotateZ(-1.5deg) translate(${((1 - b) * 360).toFixed(1)}px, ${(Math.sin(t * 1.4 + 1) * 8).toFixed(1)}px)`;\n"
     "  const on = t >= 45.4;\n"
     "  const tg = easeInOutCubic(prog(t, 45.4, 45.7));\n"
     "  $('tgKnob').style.left = (8 + 72 * tg) + 'px';\n"
     "  $('tgTrack').style.background = on ? '#10B981' : '#2a2e34';\n"
     "  $('tgTrack').style.boxShadow = on ? '0 0 40px rgba(16,185,129,0.8)' : 'none';\n"
     "  $('tgState').textContent = on ? 'ON' : 'OFF';\n"
     "  $('tgState').style.color = on ? '#10B981' : '#6B7580';\n"
     "  const x = -(((t - 44.0) * 190) % 1840);\n"
     "  $('mphTrack').style.transform = `translateX(${x.toFixed(1)}px)`;\n"
     "  document.querySelectorAll('.pil').forEach((e, i) => {\n"
     "    const p = prog(t, 45.6 + i * 0.25, 45.9 + i * 0.25);\n"
     "    e.style.opacity = (0.25 + 0.75 * p).toFixed(3);\n"
     "    e.style.borderColor = p > 0.99 ? 'rgba(16,185,129,0.55)' : 'rgba(255,255,255,0.08)';\n"
     "  });\n"
     "}\n\n"
     "function u_s4c(t) {\n"
     "  const lt = t - 52.3;\n"
     "  const k = clamp(Math.floor(lt / 2.55), 0, 7);\n"
     "  const frac = lt / 2.55 - k;\n"
     "  let f = k + (k < 7 ? easeInOutCubic(clamp((frac - 0.76) / 0.24)) : 0);\n"
     "  f = clamp(f, 0, 7);\n"
     "  const ein = easeOutCubic(prog(t, 51.8, 52.8));\n"
     "  for (let j = 0; j < 8; j++) {"),
    ("function u_s5a(t) {\n"
     "  const p = prog(t, 66.2, 74.4);\n"
     "  const e = easeInOutCubic(p) * 0.4 + p * 0.6;\n"
     "  const px = lerp(560, -560, e), py = lerp(320, -320, e), sc = lerp(0.92, 1.22, e);\n"
     "  $('gp').style.transform = `perspective(2800px) rotateX(58deg) rotateZ(-32deg) translate(${px.toFixed(1)}px, ${py.toFixed(1)}px) scale(${sc.toFixed(3)})`;\n"
     "  const act = Math.floor((t - 66.2) / 0.42) % 16;\n"
     "  for (let i = 0; i < 16; i++) {\n"
     "    const lit = (act === i) && t > 66.2;\n"
     "    const e2 = $('gc' + i);\n"
     "    e2.style.borderColor = lit ? '#10B981' : 'rgba(255,255,255,0.10)';\n"
     "    e2.style.boxShadow = lit ? '0 0 50px rgba(16,185,129,0.85)' : '0 24px 50px rgba(0,0,0,0.6)';\n"
     "  }\n"
     "  $('gpSweep').style.backgroundPosition = `${(lerp(120, -20, prog(t, 66.4, 74.2))).toFixed(1)}% 0`;\n"
     "  $('gpCap').style.opacity = (prog(t, 66.5, 67.0) * (1 - prog(t, 73.6, 74.2))).toFixed(3);\n"
     "  $('gpCap').style.transform = `translateY(${((1 - easeOutCubic(prog(t, 66.5, 67.1))) * 30).toFixed(1)}px)`;\n"
     "}\n\n"
     "function u_s5b(t) {\n"
     "  const lt = t - 75.0;\n"
     "  const e = easeInOutCubic(prog(t, 75.0, 81.0));\n"
     "  const lp = $('lpB').firstChild;\n"
     "  lp.style.top = '330px';\n"
     "  lp.style.transform = `perspective(2600px) rotateY(${lerp(-68, 26, e).toFixed(2)}deg) rotateX(7deg) rotateZ(${lerp(-3, 2, e).toFixed(2)}deg) translateY(${(Math.sin(t * 2) * 8).toFixed(1)}px)`;\n"
     "  const S = 'Pembinaan DAQ UKM ASC UM 2026';\n"
     "  $('lpBtxt').textContent = S.slice(0, Math.floor(prog(t, 75.6, 78.4) * S.length));\n"
     "  const tp = easeOutBack(prog(t, 75.1, 75.7));\n"
     "  $('s5bTxt').style.opacity = clamp(prog(t, 75.0, 75.4)).toFixed(3);\n"
     "  $('s5bTxt').style.transform = `translateY(${((1 - tp) * 40).toFixed(1)}px)`;\n"
     "}\n\n"
     "function u_s6(t) {\n"
     "  const lt = t - 81.0;\n"
     "  const em = $('emblem');\n"
     "  const ep = easeInOutCubic(prog(t, 82.3, 83.2));\n"
     "  const sc = lerp(1.0, 0.50, ep);\n"
     "  const x = lerp(960 - 180, 96, ep), y = lerp(540 - 180, 120, ep);\n"
     "  const pop = easeOutBack(prog(t, 81.0, 81.7));\n"
     "  em.style.transform = `translate(${x.toFixed(1)}px, ${y.toFixed(1)}px) scale(${(sc * (0.5 + 0.5 * pop)).toFixed(3)}) rotate(${((1 - prog(t, 81.0, 82.0)) * 120).toFixed(1)}deg)`;\n"
     "  em.style.transformOrigin = '0 0';\n"
     "  em.style.opacity = clamp(prog(t, 81.0, 81.4)).toFixed(3);\n"
     "  const flick = (lt > 1.0 && lt < 1.7 && hash(Math.floor(t * 26)) > 0.78) ? 0.5 : 1;\n"
     "  em.style.filter = `drop-shadow(0 0 ${(18 + 12 * Math.sin(t * 3)).toFixed(0)}px rgba(16,185,129,${(0.6 * flick).toFixed(2)}))`;\n"
     "  $('embArc').setAttribute('stroke-dashoffset', (942 * (1 - easeOutCubic(prog(t, 81.2, 82.2)))).toFixed(1));\n"
     "  const lp = easeOutCubic(prog(t, 82.9, 83.6));\n"
     "  $('ctaLeft').style.opacity = lp.toFixed(3);\n"
     "  $('ctaLeft').style.transform = `translateX(${((1 - lp) * -80).toFixed(1)}px)`;\n"
     "  const cp = easeOutCubic(prog(t, 83.0, 83.7));\n"
     "  const card = $('ctaCard');\n"
     "  card.style.opacity = cp.toFixed(3);\n"
     "  card.style.transform = `perspective(2600px) rotateY(${(-10 * (1 - cp) - 3 + Math.sin(t * 0.9) * 1.2).toFixed(2)}deg) translateX(${((1 - cp) * 120).toFixed(1)}px)`;\n"
     "  $('ctaDraw').setAttribute('stroke-dashoffset', (3400 * (1 - easeOutCubic(prog(t, 83.1, 84.8)))).toFixed(1));\n"
     "  [['cr1', 83.9], ['cr2', 84.35], ['cr3', 84.8], ['addr', 85.4], ['ct1', 86.0], ['ct2', 86.35]].forEach(([id, st]) => {\n"
     "    const p = easeOutBack(prog(t, st, st + 0.4));\n"
     "    const e = $(id);\n"
     "    e.style.opacity = clamp(prog(t, st, st + 0.2)).toFixed(3);\n"
     "    e.style.transform = `translateX(${((1 - p) * 50).toFixed(1)}px)`;\n"
     "  });\n"
     "  const pulse = (t > 87.0) ? (0.5 + 0.5 * Math.sin((t - 87.0) * 5)) : 0;\n"
     "  const fl = (t > 86.8 && hash(Math.floor(t * 22)) > 0.9) ? 0.55 : 1;\n"
     "  ['ct1', 'ct2'].forEach(id => {\n"
     "    $(id).style.boxShadow = `0 0 ${(14 + 34 * pulse * fl).toFixed(0)}px rgba(16,185,129,${(0.25 + 0.5 * pulse * fl).toFixed(2)})`;\n"
     "  });\n"
     "  $('igChip').style.opacity = clamp(prog(t, 83.4, 83.9)).toFixed(3);\n"
     "}",
     "function u_s5a(t) {\n"
     "  const p = prog(t, 73.2, 81.4);\n"
     "  const e = easeInOutCubic(p) * 0.4 + p * 0.6;\n"
     "  const px = lerp(560, -560, e), py = lerp(320, -320, e), sc = lerp(0.92, 1.22, e);\n"
     "  $('gp').style.transform = `perspective(2800px) rotateX(58deg) rotateZ(-32deg) translate(${px.toFixed(1)}px, ${py.toFixed(1)}px) scale(${sc.toFixed(3)})`;\n"
     "  const act = Math.floor((t - 73.2) / 0.42) % 16;\n"
     "  for (let i = 0; i < 16; i++) {\n"
     "    const lit = (act === i) && t > 73.2;\n"
     "    const e2 = $('gc' + i);\n"
     "    e2.style.borderColor = lit ? '#10B981' : 'rgba(255,255,255,0.10)';\n"
     "    e2.style.boxShadow = lit ? '0 0 50px rgba(16,185,129,0.85)' : '0 24px 50px rgba(0,0,0,0.6)';\n"
     "  }\n"
     "  $('gpSweep').style.backgroundPosition = `${(lerp(120, -20, prog(t, 73.4, 81.2))).toFixed(1)}% 0`;\n"
     "  $('gpCap').style.opacity = (prog(t, 73.5, 74.0) * (1 - prog(t, 80.6, 81.2))).toFixed(3);\n"
     "  $('gpCap').style.transform = `translateY(${((1 - easeOutCubic(prog(t, 73.5, 74.1))) * 30).toFixed(1)}px)`;\n"
     "}\n\n"
     "function u_s5b(t) {\n"
     "  const lt = t - 82.0;\n"
     "  const e = easeInOutCubic(prog(t, 82.0, 88.0));\n"
     "  const lp = $('lpB').firstChild;\n"
     "  lp.style.top = '330px';\n"
     "  lp.style.transform = `perspective(2600px) rotateY(${lerp(-68, 26, e).toFixed(2)}deg) rotateX(7deg) rotateZ(${lerp(-3, 2, e).toFixed(2)}deg) translateY(${(Math.sin(t * 2) * 8).toFixed(1)}px)`;\n"
     "  const S = 'Pembinaan DAQ UKM ASC UM 2026';\n"
     "  $('lpBtxt').textContent = S.slice(0, Math.floor(prog(t, 82.6, 85.4) * S.length));\n"
     "  const tp = easeOutBack(prog(t, 82.1, 82.7));\n"
     "  $('s5bTxt').style.opacity = clamp(prog(t, 82.0, 82.4)).toFixed(3);\n"
     "  $('s5bTxt').style.transform = `translateY(${((1 - tp) * 40).toFixed(1)}px)`;\n"
     "}\n\n"
     "function u_s6(t) {\n"
     "  const lt = t - 88.0;\n"
     "  const em = $('emblem');\n"
     "  const ep = easeInOutCubic(prog(t, 89.3, 90.2));\n"
     "  const sc = lerp(1.0, 0.50, ep);\n"
     "  const x = lerp(960 - 180, 96, ep), y = lerp(540 - 180, 120, ep);\n"
     "  const pop = easeOutBack(prog(t, 88.0, 88.7));\n"
     "  em.style.transform = `translate(${x.toFixed(1)}px, ${y.toFixed(1)}px) scale(${(sc * (0.5 + 0.5 * pop)).toFixed(3)}) rotate(${((1 - prog(t, 88.0, 89.0)) * 120).toFixed(1)}deg)`;\n"
     "  em.style.transformOrigin = '0 0';\n"
     "  em.style.opacity = clamp(prog(t, 88.0, 88.4)).toFixed(3);\n"
     "  const flick = (lt > 1.0 && lt < 1.7 && hash(Math.floor(t * 26)) > 0.78) ? 0.5 : 1;\n"
     "  em.style.filter = `drop-shadow(0 0 ${(18 + 12 * Math.sin(t * 3)).toFixed(0)}px rgba(16,185,129,${(0.6 * flick).toFixed(2)}))`;\n"
     "  $('embArc').setAttribute('stroke-dashoffset', (942 * (1 - easeOutCubic(prog(t, 88.2, 89.2)))).toFixed(1));\n"
     "  const lp = easeOutCubic(prog(t, 89.9, 90.6));\n"
     "  $('ctaLeft').style.opacity = lp.toFixed(3);\n"
     "  $('ctaLeft').style.transform = `translateX(${((1 - lp) * -80).toFixed(1)}px)`;\n"
     "  const cp = easeOutCubic(prog(t, 90.0, 90.7));\n"
     "  const card = $('ctaCard');\n"
     "  card.style.opacity = cp.toFixed(3);\n"
     "  card.style.transform = `perspective(2600px) rotateY(${(-10 * (1 - cp) - 3 + Math.sin(t * 0.9) * 1.2).toFixed(2)}deg) translateX(${((1 - cp) * 120).toFixed(1)}px)`;\n"
     "  $('ctaDraw').setAttribute('stroke-dashoffset', (3400 * (1 - easeOutCubic(prog(t, 90.1, 91.8)))).toFixed(1));\n"
     "  [['cr1', 90.9], ['cr2', 91.35], ['cr3', 91.8], ['addr', 92.4], ['ct1', 93.0], ['ct2', 93.35]].forEach(([id, st]) => {\n"
     "    const p = easeOutBack(prog(t, st, st + 0.4));\n"
     "    const e = $(id);\n"
     "    e.style.opacity = clamp(prog(t, st, st + 0.2)).toFixed(3);\n"
     "    e.style.transform = `translateX(${((1 - p) * 50).toFixed(1)}px)`;\n"
     "  });\n"
     "  const pulse = (t > 94.0) ? (0.5 + 0.5 * Math.sin((t - 94.0) * 5)) : 0;\n"
     "  const fl = (t > 93.8 && hash(Math.floor(t * 22)) > 0.9) ? 0.55 : 1;\n"
     "  ['ct1', 'ct2'].forEach(id => {\n"
     "    $(id).style.boxShadow = `0 0 ${(14 + 34 * pulse * fl).toFixed(0)}px rgba(16,185,129,${(0.25 + 0.5 * pulse * fl).toFixed(2)})`;\n"
     "  });\n"
     "  $('igChip').style.opacity = clamp(prog(t, 90.4, 90.9)).toFixed(3);\n"
     "}"),
    ("  if (t >= 33.7 && t < 42.4) u_s4a(t);\n"
     "  if (t >= 41.7 && t < 50.4) u_s4b(t);\n"
     "  if (t >= 49.7 && t < 66.4) u_s4c(t);\n"
     "  if (t >= 65.7 && t < 75.4) u_s5a(t);\n"
     "  if (t >= 74.7 && t < 81.4) u_s5b(t);\n"
     "  if (t >= 80.7) u_s6(t);\n"
     "  streaks(t);\n"
     "  let fl = flashAt(t);\n"
     "  if (t > 74.2 && t < 75.1) fl = Math.max(fl, easeInOutCubic(prog(t, 74.2, 74.9)) * (1 - prog(t, 74.95, 75.25)));\n"
     "  $('flash').style.opacity = fl.toFixed(3);\n"
     "  $('fadeBlack').style.opacity = prog(t, 94.2, 95.0).toFixed(3);",
     "  if (t >= 33.7 && t < 44.4) u_s4a(t);\n"
     "  if (t >= 43.7 && t < 52.4) u_s4b(t);\n"
     "  if (t >= 51.7 && t < 73.4) u_s4c(t);\n"
     "  if (t >= 72.7 && t < 82.4) u_s5a(t);\n"
     "  if (t >= 81.7 && t < 88.4) u_s5b(t);\n"
     "  if (t >= 87.7) u_s6(t);\n"
     "  streaks(t);\n"
     "  let fl = flashAt(t);\n"
     "  if (t > 81.2 && t < 82.1) fl = Math.max(fl, easeInOutCubic(prog(t, 81.2, 81.9)) * (1 - prog(t, 81.95, 82.25)));\n"
     "  $('flash').style.opacity = fl.toFixed(3);\n"
     "  $('fadeBlack').style.opacity = prog(t, 101.2, 102.0).toFixed(3);"),
]

# Also update the mini phones loop modulo from 6 to 8: (r*6+i)*230+40 -> (r*8+i)*230+40
replacements.append(
    ("mp += `<div class=\"mph\" style=\"left:${(r*6+i)*230+40}px;\"><img src=\"${imgP(PHONE_FOR[pi])}\"></div>`;",
     "mp += `<div class=\"mph\" style=\"left:${(r*8+i)*230+40}px;\"><img src=\"${imgP(PHONE_FOR[pi])}\"></div>`;")
)

out = src
for idx, (old, new) in enumerate(replacements):
    if old not in out:
        raise RuntimeError(f"Replacement #{idx} failed to match:\n{old[:120]}")
    assert out.count(old) == 1, f"Replacement #{idx} matched multiple times"
    out = out.replace(old, new)

dst = os.path.join(P, "master_v3.html")
with open(dst, "w", encoding="utf-8") as f:
    f.write(out)

print(f"Wrote {dst} cleanly ({len(replacements)} exact patches applied)")
