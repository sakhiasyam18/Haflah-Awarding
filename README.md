# Recap Pembinaan DAQ — UKM ASC Universitas Negeri Malang 2026

Source code sistem video *motion graphics* **1920×1080 (30 fps)** berbasis HTML5/CSS/WebGL (Three.js) dan Python Chrome CDP (`Headless Chromium` + `FFmpeg`) untuk rangkuman 15 karya **Pembinaan Desain Aplikasi Al-Qur'an (DAQ) — UKM ASC UM 2026**.

> Catatan Git: Sesuai `.gitignore`, seluruh file media (`.mp4`, `.jpg`, `.jpeg`, `.png`, `.wav`, `.pdf`, `.docx`) serta folder mentah lokal tidak disertakan ke repositori GitHub agar fokus tetap pada *source code*.

---

## Struktur Direktori Kode

```text
.
├── .gitignore
├── README.md
├── Project_V3_Source/                  # Source utama video recap V2, V3, dan V4
│   ├── master_v4.html                  # Versi aktif V4 (104.0s) — Mixed Opening, STEKO Typo, Glassy Phone, SDH Pinboard, Real 3D MacBook Pro M3
│   ├── master_v3.html                  # Versi stabil V3 (102.0s, 15 karya)
│   ├── master_v2.html                  # Versi V2 (95.0s, 13 karya)
│   ├── render_16x9.py                  # Renderer Chrome CDP -> FFmpeg (mode --preview & full render)
│   ├── render_master.py                # Renderer CDP segmen paralel + multi-column preview sheet
│   ├── check_v4_glb.py                 # Script uji visual frame 3D MacBook via HTTP CDP & file:///
│   ├── audio_studio.py                 # Engine sintesis audio prosedural stereo (44.1 kHz WAV)
│   ├── build_master_v2_audio.py        # Generator musik & SFX V2
│   ├── build_master_v3_audio.py        # Generator musik & SFX sinkron V3
│   ├── assemble_and_verify_v3.py       # Muxing segmen video + audio AAC & verifikasi OpenCV/FFmpeg
│   ├── PROMPT_ATURAN_AI.txt            # Panduan aturan teknis deterministik untuk modifikasi HTML via AI
│   ├── master_assets/
│   │   └── three_macbook_bundle.js     # Bundle offline Three.js r147 + GLTFLoader + RoomEnvironment + uncompressed GLB & screen URI
│   └── three_build/                    # Utilitas & file dekompresi model 3D Three.js (macbook16_plain.glb, loaders)
├── macbook nya/                        # Source model 3D MacBook Pro M3 16" & JSX reference
│   ├── macbook-16.glb
│   ├── macbook-16-transformed.glb
│   ├── Macbook-16.jsx
│   ├── macbook.glb
│   ├── macbook-transformed.glb
│   └── Macbook.jsx
└── Archive_Build_Scripts/              # Arsip generator & builder iterasi awal
    ├── v1_showreel/                    # Prototipe vertical showreel awal
    ├── v1_module_generators/           # Script generator HTML & audio per-aplikasi
    └── v2_v3_builders/                 # Script builder aset, font/crop helper & penyusun V2/V3
```

---

## Fitur & Alur Timeline `master_v4.html` (`01:44.0`)

`master_v4.html` berjalan secara **deterministik penuh** lewat fungsi global `window.renderFrame(fidx, t)` serta dilengkapi kontrol pemutar manual (`initManualPreview`) otomatis saat dibuka langsung lewat browser (`file:///`):

| Section | Waktu (`s`) | Deskripsi |
| :--- | :--- | :--- |
| **S1** | `00.0 – 06.0` | **Mixed Opening**: Aura glow teaser, medali logo resmi DAQ, search bar `Pembinaan DAQ 2026`, *skeleton-to-live* 6-card feed, & tombol konfirmasi hijau |
| **S2** | `06.0 – 11.0` | **Bento Hero & STEKO Kinetic Typography**: Kata kunci *RECAP · IDE-IDE DAQ · 15 KARYA · SATU PERIODE · 2026* dengan *Triple Outline Echo* & kisi 15 karya |
| **S3a** | `11.0 – 14.5` | **3D MacBook Pro M3 (Light Studio)**: Showcase real-time WebGL Three.js untuk web *Al Mumtazah*, *HIFZFLOW*, dan *HARFI* dalam aspek rasio layar 16:9 bebas notch |
| **S3b** | `14.5 – 36.0` | **Web 3D Radial Orbit**: Orbit 3D showcase 7 karya platform web |
| **S4a** | `36.0 – 46.0` | **Diagonal 3D Track**: Showcase 8 karya Mobile App & AI dalam perspektif miring |
| **S4b** | `46.0 – 54.0` | **Dual Floating Cards + Toggle ON**: Transisi interaktif klaster Mobile & AI |
| **S4c** | `54.0 – 75.0` | **3D Phone Card-Fan & Glassy Carousel V2**: Transisi kipas ponsel dan showcase kaca untuk 8 aplikasi mobile |
| **S5a** | `75.0 – 84.0` | **Polaroid Pinboard Collage**: Kolase 15 kartu karya + kartu summary `15 KARYA · 2026` di atas papan gelap bertekstur |
| **S5b** | `84.0 – 90.0` | **360° Orbital 3D MacBook Outro**: Rotasi *orbital pass* 364° menampilkan bodi aluminium CNC, logo Apple belakang, serta layar penutup *Pembinaan DAQ UKM ASC UM 2026* |
| **S6** | `90.0 – 104.0` | **Closing Emblem & CTA**: Medali logo resmi DAQ, info pembinaan rutin (Rabu & Jumat, Masjid Al-Hikmah UM), Instagram `@daq_asc_um`, & narahubung |

---

## 15 Karya Pembinaan DAQ 2026

**Klaster Web & Qur'an (01–07):**
1. **Al Mumtazah** — M. Risky Hermawan
2. **HIFZFLOW** — Dewi Nor Laila, Aisya Jaziera, Rosyada Nur M.
3. **HARFI** — Citra Nurmagumita Sani
4. **DAQDaily** — Citra Nurmagumita Sani
5. **Baitul-Amanah** — Siti Nabila Septiani
6. **Atsar** — Sahda Tsabita Khansa, Fitri Salwa Hervanda
7. **QalbuCare** — Dewi Nor Laila, Najwa Azizah Khairunnisa

**Klaster Mobile App & AI (08–15):**
8. **Ritun** — M. Rifky Wicaksana, Asyam Sakhi M., Mukaromah
9. **DZIKR** — Shofiyyah Awwalur Rohmah
10. **Fiqih Pedia** — Fitri Salwa Hervanda, Sahda Tsabita Khansa
11. **KHATIN** — Muhammad Ammar Ayyash, Habibulloh Zamzami
12. **Learning Qur'an** — Shofiyyah Awwalur Rohmah
13. **Rizcycle** — Citra Nurmagumita Sani
14. **ABSAR** — Asyam Sakhi Maulana, Emil Mustafidul Walida Ismani
15. **TARTILENS** — Amarsya Windy Nurdiana

---

## Cara Pakai

### 1. Preview Langsung di Browser (Tanpa Render)
Buka langsung `Project_V3_Source/master_v4.html` di Google Chrome / Edge.
HUD kontrol di bagian bawah menyediakan tombol **Play/Pause**, slider waktu (*Space* untuk play/pause, panah kiri/kanan `±1s`), serta tombol lompat langsung ke setiap section (`S1 Opening` .. `S6 CTA`).
> Pastikan folder lokal `Project_V3_Source/master_assets/` berisi file aset `.jpg` dan `three_macbook_bundle.js` saat mempreview di browser.

### 2. Pratinjau Frame atau Render Video Final (Python)
Kebutuhan Python:
- Python 3.10+
- Google Chrome terinstal (`C:\Program Files\Google\Chrome\Application\chrome.exe`)
- Paket Python: `opencv-python`, `numpy`, `websockets`, `imageio-ffmpeg`

Contoh uji sheet pratinjau cepat (`--preview`):
```bash
python Project_V3_Source/render_16x9.py --html Project_V3_Source/master_v4.html --assets Project_V3_Source/master_assets --audio unused --out unused --duration 104 --preview Project_V3_Source/_preview_tmp/preview.jpg
```

---

## Atribusi Aset 3D

Model 3D MacBook Pro M3 16" pada scene `s3a` & `s5b` menggunakan model:
- **Title:** *macbook pro M3 16 inch 2024*
- **Author:** [jackbaeten](https://sketchfab.com/jackbaeten)
- **Source:** https://sketchfab.com/3d-models/macbook-pro-m3-16-inch-2024-8e34fc2b303144f78490007d91ff57c4
- **License:** [CC-BY-4.0](http://creativecommons.org/licenses/by/4.0/)
