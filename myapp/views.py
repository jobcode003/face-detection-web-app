from django.shortcuts import render
from django.http import StreamingHttpResponse
import cv2
from ultralytics import YOLO

# Load your YOLO model once (not inside function)
model = YOLO("best.pt")

def home(request):
    return render(request, "index.html")


def gen_frames():  # Generator to stream frames
    cap = cv2.VideoCapture(0)
    while True:
        success, frame = cap.read()
        if not success:
            break

        # Run YOLO on the frame
        results = model(frame)
        annotated_frame = results[0].plot()

        # Encode frame to JPEG
        ret, buffer = cv2.imencode('.jpg', annotated_frame)
        frame = buffer.tobytes()

        # Stream the frame
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


def webcam(request):
    # Stream the frames to the browser
    return StreamingHttpResponse(gen_frames(),
                                 content_type='multipart/x-mixed-replace; boundary=frame')
