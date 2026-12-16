import cv2
from http.server import HTTPServer, BaseHTTPRequestHandler

HOST = "127.0.0.1"
PORT = 8765

camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)
camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)


class CameraHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path != "/stream":
            self.send_error(404)
            return

        self.send_response(200)
        self.send_header(
            "Content-Type",
            "multipart/x-mixed-replace; boundary=frame"
        )
        self.end_headers()

        try:
            while True:
                success, frame = camera.read()

                if not success:
                    print("Camera frame acquisition failed.")
                    break

                success, jpeg = cv2.imencode(
                    ".jpg", frame,
                    [cv2.IMWRITE_JPEG_QUALITY, 85]
                )

                if not success:
                    continue

                data = jpeg.tobytes()

                self.wfile.write(b"--frame\r\n")
                self.wfile.write(b"Content-Type: image/jpeg\r\n")
                self.wfile.write(
                    f"Content-Length: {len(data)}\r\n\r\n".encode()
                )
                self.wfile.write(data)
                self.wfile.write(b"\r\n")
                self.wfile.flush()

        except OSError:
            print("Camera client disconnected.")


try:
    if not camera.isOpened():
        raise RuntimeError("Unable to open webcam.")

    success, frame = camera.read()

    if not success:
        raise RuntimeError("Unable to capture initial frame.")

    print("Camera opened successfully.")
    print("Frame shape:", frame.shape)

    with HTTPServer((HOST, PORT), CameraHandler) as server:
        print("CW2 webcam stream ready.")
        print(f"http://{HOST}:{PORT}/stream")
        server.serve_forever()

except KeyboardInterrupt:
    print("Stopping webcam stream.")

finally:
    camera.release()
    print("Webcam released.")