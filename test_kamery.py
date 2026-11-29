import cv2
import os

# Vyskúšaj rôzne varianty URL (pridaj meno/heslo ak ho kamera vyžaduje, napr. admin:heslo@...)
# Bežné formáty: rtsp://admin:12345@192.168.1.88:554/stream1, /live/ch0, /h264Preview_01_main, /
rtsp_urls = [
    "rtsp://admin:12345@192.168.1.88:554/stream1",
    "rtsp://admin:@192.168.1.88:554/stream1",
    "rtsp://192.168.1.88:554/live/ch0",
    "rtsp://192.168.1.88:554/h264Preview_01_main"
]

os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = "rtsp_transport;tcp"

for url in rtsp_urls:
    print(f"\n[+] Testujem URL: {url}")
    cap = cv2.VideoCapture(url, cv2.CAP_FFMPEG)
    
    if cap.isOpened():
        ret, frame = cap.read()
        if ret and frame is not None:
            h, w, c = frame.shape
            print(f"[ok] ÚSPECH! Kamera odpovedá. Rozlíšenie: {w}x{h}")
            cv2.imwrite("kamera_snimok.jpg", frame)
            print("[+] Snímok uložený ako kamera_snimok.jpg")
            cap.release()
            break
        else:
            print("[!] Stream sa otvoril, ale nepodarilo sa prečítať frame.")
    else:
        print("[!] Nepodarilo sa otvoriť túto URL.")
    cap.release()
print("\n[+] Ukončené.")
