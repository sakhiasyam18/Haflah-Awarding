import os
import cv2
import numpy as np

P = r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\scratch\prod_16x9"
OUT = os.path.join(P, "master_assets")
ABSAR_DIR = r"d:\DAQ GARAPAN\absar"
TARTILENS_VID = r"D:\DAQ GARAPAN\Portoppolio\gemini_generated_video_37996ad9.mp4"


def unsharp(img, amount=0.45):
    blur = cv2.GaussianBlur(img, (0, 0), 1.4)
    return cv2.addWeighted(img, 1.0 + amount, blur, -amount, 0)


def rounded_mask(w, h, r):
    m = np.zeros((h, w), dtype=np.uint8)
    cv2.rectangle(m, (r, 0), (w - r, h), 255, -1)
    cv2.rectangle(m, (0, r), (w, h - r), 255, -1)
    for cx, cy in ((r, r), (w - r, r), (r, h - r), (w - r, h - r)):
        cv2.circle(m, (cx, cy), r, 255, -1)
    return m


def make_studio_trio(screens, bg_top, bg_bot, accent_bgr, out_path):
    W, H = 1400, 715
    yy = np.linspace(0.0, 1.0, H)[:, None]
    canvas = np.zeros((H, W, 3), dtype=np.float32)
    for c in range(3):
        canvas[:, :, c] = bg_top[c] * (1.0 - yy) + bg_bot[c] * yy

    # Subtle radial emerald spotlight behind center phone
    Y, X = np.ogrid[:H, :W]
    glow = np.exp(-(((X - W * 0.5) / 460.0) ** 2 + ((Y - H * 0.45) / 290.0) ** 2))
    for c in range(3):
        canvas[:, :, c] += glow * accent_bgr[c] * 0.24
    canvas = np.clip(canvas, 0, 255).astype(np.uint8)

    # 3 phones layout: left, right (slightly smaller), center (hero front)
    slots = [
        (0, 280, 608, 352, 84, False),
        (2, 280, 608, 1048, 84, False),
        (1, 316, 672, 700, 22, True),
    ]
    for idx, pw, ph, cx, y0, is_center in slots:
        scr = cv2.resize(screens[idx], (pw - 16, ph - 16), interpolation=cv2.INTER_LANCZOS4)
        x0 = cx - pw // 2
        # Soft drop shadow
        sh = np.zeros((H, W), dtype=np.float32)
        cv2.rectangle(sh, (x0 + 8, y0 + 18), (x0 + pw + 8, y0 + ph + 18), 1.0, -1)
        sh = cv2.GaussianBlur(sh, (51, 51), 16)
        for c in range(3):
            canvas[:, :, c] = (canvas[:, :, c] * (1.0 - 0.58 * sh)).astype(np.uint8)

        # Phone chassis
        body = np.full((ph, pw, 3), (38, 42, 48) if not is_center else (24, 28, 32), dtype=np.uint8)
        m_body = rounded_mask(pw, ph, 38 if is_center else 32)
        m_scr = rounded_mask(pw - 16, ph - 16, 30 if is_center else 25)
        body[8 : ph - 8, 8 : pw - 8] = np.where(
            m_scr[:, :, None] > 0, scr, body[8 : ph - 8, 8 : pw - 8]
        )
        roi = canvas[y0 : y0 + ph, x0 : x0 + pw]
        canvas[y0 : y0 + ph, x0 : x0 + pw] = np.where(m_body[:, :, None] > 0, body, roi)

        # Crisp bezel border highlight
        border_col = (129, 185, 16) if is_center else (120, 125, 130)
        # Draw subtle rounded border using morphological gradient on m_body
        edge = cv2.dilate(m_body, np.ones((3, 3), np.uint8)) - cv2.erode(m_body, np.ones((3, 3), np.uint8))
        roi2 = canvas[y0 : y0 + ph, x0 : x0 + pw]
        for c in range(3):
            roi2[:, :, c] = np.where(edge > 0, int(border_col[c]), roi2[:, :, c])

    cv2.imwrite(out_path, canvas, [cv2.IMWRITE_JPEG_QUALITY, 92])


def extract_absar():
    def load_absar(fname):
        im = cv2.imread(os.path.join(ABSAR_DIR, fname))
        if im is None:
            raise RuntimeError(f"Missing {fname}")
        # Crop Android top status bar (y<52) and bottom gesture nav (y>1528)
        return im[52:1528, :]

    s_santri = load_absar("santri_03_beranda_dashboard.jpg")
    s_ustadz = load_absar("ustadz_07_beranda_dashboard.jpg")
    s_rank = load_absar("ustadz_14_papan_peringkat_poin.jpg")
    s_roster = load_absar("ustadz_09_roster_kelas_csv.jpg")
    s_login = load_absar("ustadz_01_login_wifi.jpg")

    # Uploaded real multi-face recognition screen (Hasil Jepretan 5/5)
    up_cam = cv2.imread(r"C:\Users\argon\.gemini\antigravity\brain\ea1bc44a-6cb2-4aa4-bca7-51a45356a154\.user_uploaded\media_1796319176631_93584015.jpg")
    if up_cam is None:
        raise RuntimeError("Missing uploaded ABSAR screenshot")
    s_face_raw = up_cam[48:958, :]
    black_top = np.zeros((38, s_face_raw.shape[1], 3), dtype=np.uint8)
    s_face_safe = unsharp(cv2.resize(np.vstack([black_top, s_face_raw]), (620, 1272), interpolation=cv2.INTER_LANCZOS4), amount=0.35)

    # Hero vertical screen for S4b/S4c phone slider: real multi-face detection!
    cv2.imwrite(os.path.join(OUT, "phone_absar.jpg"), s_face_safe, [cv2.IMWRITE_JPEG_QUALITY, 92])

    make_studio_trio(
        [s_santri, s_face_safe, s_ustadz],
        bg_top=(18, 22, 16),
        bg_bot=(8, 11, 10),
        accent_bgr=(129, 185, 16),
        out_path=os.path.join(OUT, "still_absar_A.jpg"),
    )
    make_studio_trio(
        [s_login, s_roster, s_rank],
        bg_top=(16, 20, 24),
        bg_bot=(8, 10, 13),
        accent_bgr=(129, 185, 16),
        out_path=os.path.join(OUT, "still_absar_B.jpg"),
    )
    print("ABSAR assets saved")


def extract_tartilens():
    cap = cv2.VideoCapture(TARTILENS_VID)
    frames = {}
    crops = {
        90: (64, 682, 496, 794),
        122: (70, 686, 496, 794),
        138: (70, 686, 496, 794),
        170: (70, 686, 496, 794),
    }
    for fi, (y0, y1, x0, x1) in crops.items():
        cap.set(cv2.CAP_PROP_POS_FRAMES, fi)
        ok, fr = cap.read()
        if not ok:
            raise RuntimeError(f"Failed TARTILENS f={fi}")
        scr = fr[y0:y1, x0:x1]
        # Pad solid top strip from header bg so Dynamic Island sits cleanly above title
        top_row = np.median(scr[2:6, 40:120], axis=(0, 1)).astype(np.uint8)
        top_pad = np.full((26, scr.shape[1], 3), top_row, dtype=np.uint8)
        scr = np.vstack([top_pad, scr])
        up = unsharp(cv2.resize(scr, (620, 1296), interpolation=cv2.INTER_LANCZOS4), amount=0.35)
        frames[fi] = up
    cap.release()

    # Hero portrait phone for S4b/S4c slider: f=138 (Hasil Evaluasi Bacaan — sharpest Indonesian text + UI)
    cv2.imwrite(os.path.join(OUT, "phone_tartilens.jpg"), frames[138], [cv2.IMWRITE_JPEG_QUALITY, 92])

    make_studio_trio(
        [frames[90], frames[138], frames[170]],
        bg_top=(24, 19, 14),
        bg_bot=(10, 9, 8),
        accent_bgr=(129, 185, 16),
        out_path=os.path.join(OUT, "still_tartilens_A.jpg"),
    )
    make_studio_trio(
        [frames[122], frames[170], frames[138]],
        bg_top=(20, 17, 13),
        bg_bot=(9, 10, 11),
        accent_bgr=(129, 185, 16),
        out_path=os.path.join(OUT, "still_tartilens_B.jpg"),
    )
    print("TARTILENS assets saved")


def build_check_sheet():
    a1 = cv2.resize(cv2.imread(os.path.join(OUT, "still_absar_A.jpg")), (700, 358))
    a2 = cv2.resize(cv2.imread(os.path.join(OUT, "still_absar_B.jpg")), (700, 358))
    t1 = cv2.resize(cv2.imread(os.path.join(OUT, "still_tartilens_A.jpg")), (700, 358))
    t2 = cv2.resize(cv2.imread(os.path.join(OUT, "still_tartilens_B.jpg")), (700, 358))
    pa = cv2.resize(cv2.imread(os.path.join(OUT, "phone_absar.jpg")), (340, 690))
    pt = cv2.resize(cv2.imread(os.path.join(OUT, "phone_tartilens.jpg")), (340, 690))

    left = np.vstack([np.hstack([a1, a2]), np.hstack([t1, t2])])
    right = np.vstack([
        cv2.resize(np.hstack([pa, pt]), (700, 716), interpolation=cv2.INTER_AREA)
    ])
    sheet = np.hstack([left, right])
    cv2.imwrite(os.path.join(P, "v3_new_assets_check.jpg"), sheet, [cv2.IMWRITE_JPEG_QUALITY, 90])
    print("saved v3_new_assets_check.jpg")


if __name__ == "__main__":
    extract_absar()
    extract_tartilens()
    build_check_sheet()
