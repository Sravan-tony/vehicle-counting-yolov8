"""Vehicle detection, tracking and line-crossing counts with YOLOv8 + ByteTrack.

python count_vehicles.py --source traffic.mp4 --line 0.6 --save output/annotated.mp4
python count_vehicles.py --source 0          # webcam"""
import argparse
import csv
import time
from collections import defaultdict
from pathlib import Path

import cv2
from ultralytics import YOLO

VEHICLES = {2: "car", 3: "motorbike", 5: "bus", 7: "truck"}   # COCO class ids

ap = argparse.ArgumentParser()
ap.add_argument("--source", default="0")
ap.add_argument("--model", default="yolov8n.pt", help="yolov8n/s/m.pt (auto-downloads)")
ap.add_argument("--line", type=float, default=0.6, help="counting line height (0–1 of frame)")
ap.add_argument("--conf", type=float, default=0.35)
ap.add_argument("--save", help="write annotated video here")
ap.add_argument("--no-window", action="store_true")
args = ap.parse_args()

model = YOLO(args.model)
cap = cv2.VideoCapture(int(args.source) if args.source.isdigit() else args.source)
fps_in = cap.get(cv2.CAP_PROP_FPS) or 25
writer = None
last_y, counted = {}, set()
totals, direction = defaultdict(int), {"down": 0, "up": 0}
Path("output").mkdir(exist_ok=True)
events = csv.writer(open("output/crossings.csv", "w", newline=""))
events.writerow(["time_s", "track_id", "class", "direction"])
frame_no, t0 = 0, time.time()

while True:
    ok, frame = cap.read()
    if not ok:
        break
    frame_no += 1
    h, w = frame.shape[:2]
    line_y = int(h * args.line)
    res = model.track(frame, persist=True, conf=args.conf, classes=list(VEHICLES),
                      tracker="bytetrack.yaml", verbose=False)[0]
    if res.boxes.id is not None:
        for (x1, y1, x2, y2), tid, cls in zip(res.boxes.xyxy.int().tolist(),
                                              res.boxes.id.int().tolist(), res.boxes.cls.int().tolist()):
            cy = (y1 + y2) // 2
            prev = last_y.get(tid)
            if prev is not None and tid not in counted and (prev - line_y) * (cy - line_y) < 0:
                counted.add(tid)
                d = "down" if cy > prev else "up"
                totals[VEHICLES[cls]] += 1
                direction[d] += 1
                events.writerow([round(frame_no / fps_in, 2), tid, VEHICLES[cls], d])
            last_y[tid] = cy
            color = (0, 200, 0) if tid in counted else (255, 200, 0)
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            cv2.putText(frame, f"{VEHICLES[cls]} #{tid}", (x1, y1 - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)

    cv2.line(frame, (0, line_y), (w, line_y), (0, 0, 255), 2)
    panel = [f"{k}: {v}" for k, v in sorted(totals.items())] + [f"down {direction['down']}  up {direction['up']}"]
    for i, t in enumerate(panel):
        cv2.putText(frame, t, (10, 30 + 26 * i), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 0, 255), 2)
    cv2.putText(frame, f"{frame_no / (time.time() - t0):.1f} fps", (w - 120, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

    if args.save:
        if writer is None:
            Path(args.save).parent.mkdir(parents=True, exist_ok=True)
            writer = cv2.VideoWriter(args.save, cv2.VideoWriter_fourcc(*"mp4v"), fps_in, (w, h))
        writer.write(frame)
    if not args.no_window:
        cv2.imshow("vehicle counting", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

if writer:
    writer.release()
print("totals:", dict(totals), "| directions:", direction)
