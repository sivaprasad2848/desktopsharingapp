import socket
import struct
import zlib
import mss
from PIL import Image
import io

#HOST = "0.0.0.0"  # Listen on all network interfaces
HOST = "127.0.0.1"
PORT = 9999

def start_host():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(1)
    print(f"Waiting for viewer on port {PORT}...")
    conn, addr = server.accept()
    print(f"Connected to {addr}")

    with mss.mss() as sct:
        monitor = sct.monitors[1]  # Primary display

        try:
            while True:
                # 1. Capture screen
                sct_img = sct.grab(monitor)
                img = Image.frombytes("RGB", sct_img.size, sct_img.bgra, "raw", "BGRX")

                # 2. Resize & compress to JPEG to reduce latency
                img = img.resize((1280, 720), Image.Resampling.LANCZOS)
                buf = io.BytesIO()
                img.save(buf, format="JPEG", quality=60)
                compressed = zlib.compress(buf.getvalue(), level=1)

                # 3. Send frame size (4-byte header) followed by payload
                size = struct.pack(">L", len(compressed))
                conn.sendall(size + compressed)
        except (ConnectionResetError, BrokenPipeError):
            print("Viewer disconnected.")
        finally:
            conn.close()
            server.close()

if __name__ == "__main__":
    start_host()