# motion_detect.py
import cv2
import datetime
import os
import time
from pesan_wa import send_alert

# --- Konfigurasi umum ---
SAVE_DIR = "snapshots"
os.makedirs(SAVE_DIR, exist_ok=True)

CAM_INDEX = 0  # kamera default
MOTION_AREA_THRESHOLD = 2000  # semakin besar = makin tidak sensitif
REARM_DELAY_SECONDS = 5  # jeda antar notifikasi agar tidak spam

# --- Buka kamera ---
cap = cv2.VideoCapture(CAM_INDEX)
if not cap.isOpened():
    raise SystemExit("ERROR: Camera not accessible. Periksa index kamera atau permission.")

# --- Ambil frame awal sebagai pembanding (background) ---
ret, frame = cap.read()
if not ret:
    raise SystemExit("ERROR: tidak bisa baca frame awal dari kamera")

first_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
first_gray = cv2.GaussianBlur(first_gray, (21, 21), 0)

last_alert_time = 0

print("Starting motion detection... Tekan 'q' untuk keluar.")

# --- Loop utama ---
while True:
    ret, frame = cap.read()
    if not ret:
        print("Warning: Frame hilang, keluar dari loop.")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (21, 21), 0)

    # Bandingkan frame sekarang dengan frame awal
    frame_delta = cv2.absdiff(first_gray, gray)
    thresh = cv2.threshold(frame_delta, 25, 255, cv2.THRESH_BINARY)[1]
    thresh = cv2.dilate(thresh, None, iterations=2)

    contours, _ = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    motion_detected = False

    for c in contours:
        if cv2.contourArea(c) < MOTION_AREA_THRESHOLD:
            continue
        (x, y, w, h) = cv2.boundingRect(c)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
        motion_detected = True

    # --- Jika ada gerakan ---
    now = time.time()
    if motion_detected and (now - last_alert_time > REARM_DELAY_SECONDS):
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        image_path = os.path.join(SAVE_DIR, f"motion_{timestamp}.jpg")
        cv2.imwrite(image_path, frame)

        print(f"[⚠️] Gerakan terdeteksi! Gambar disimpan: {image_path}")
        send_alert(f"Peringatan! Gerakan terdeteksi pada {timestamp}")
        last_alert_time = now

    cv2.imshow("Camera Feed", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
