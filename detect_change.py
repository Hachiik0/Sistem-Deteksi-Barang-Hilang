import cv2

# Buka kamera
cam = cv2.VideoCapture(0)

# Ambil frame pertama sebagai "gambar awal"
ret, frame1 = cam.read()
frame1 = cv2.cvtColor(frame1, cv2.COLOR_BGR2GRAY)  # ubah ke grayscale

while True:
    ret, frame2 = cam.read()
    frame2 = cv2.cvtColor(frame2, cv2.COLOR_BGR2GRAY)

    # Hitung perbedaan absolut
    diff = cv2.absdiff(frame1, frame2)

    # Threshold biar kelihatan jelas mana yang berubah
    _, thresh = cv2.threshold(diff, 10, 255, cv2.THRESH_BINARY)

    # Tampilkan hasil
    cv2.imshow("Perbedaan", thresh)

    # Kalau tekan 'q', keluar
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

    # Update frame awal (biar terus bandingkan dengan frame baru)
    frame1 = frame2

cam.release()
cv2.destroyAllWindows()
