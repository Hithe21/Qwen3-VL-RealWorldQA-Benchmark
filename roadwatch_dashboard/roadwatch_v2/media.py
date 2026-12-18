import time
import uuid
import cv2
from .store import OUT

def _folder():
    path = OUT / uuid.uuid4().hex[:8]
    path.mkdir(parents=True)
    return path

def extract_frames(video, count):
    cap = cv2.VideoCapture(str(video))
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 25
    folder, frames = _folder(), []
    n = min(int(count), total)
    for i in range(n):
        index = int((i + 0.5) * total / n)
        cap.set(cv2.CAP_PROP_POS_FRAMES, index)
        ok, img = cap.read()
        if ok:
            path = folder / f"frame_{index:06d}.jpg"
            cv2.imwrite(str(path), img)
            frames.append((str(path), f"{index / fps:.1f}s"))
    cap.release()
    return frames

def detect(image, weights, conf):
    from ultralytics import YOLO
    model = YOLO(weights)
    start = time.perf_counter()
    r = model.predict(str(image), conf=conf, verbose=False)[0]
    seconds = round(time.perf_counter() - start, 2)
    path = _folder() / "detections.jpg"
    cv2.imwrite(str(path), r.plot())
    rows = [[r.names[int(b.cls)], round(float(b.conf), 3),
             str([round(v) for v in b.xyxy[0].tolist()])] for b in r.boxes]
    return str(path), rows, seconds
