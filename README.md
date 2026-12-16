# Vehicle Detection, Tracking & Counting (YOLOv8)

Count cars, bikes, buses and trucks crossing a line in traffic video, with direction and per-vehicle logs.

![Python](https://img.shields.io/badge/-Python-informational) ![YOLOv8](https://img.shields.io/badge/-YOLOv8-informational) ![ByteTrack](https://img.shields.io/badge/-ByteTrack-informational) ![OpenCV](https://img.shields.io/badge/-OpenCV-informational) ![Computer Vision](https://img.shields.io/badge/-Computer%20Vision-informational)

![Demo](docs/demo.gif)
<!-- TODO: record a 10–20 s demo and save it as docs/demo.gif -->

## Overview
YOLOv8 detects vehicles and ByteTrack gives each one a persistent ID across frames. A vehicle is counted exactly once when its centre crosses a virtual line; direction (up/down) comes from the sign change. Outputs an annotated video and a CSV of every crossing for traffic analysis.

## Features
- Detection of car / motorbike / bus / truck (COCO classes)
- Multi-object tracking with persistent IDs (ByteTrack)
- Line-crossing counts per class and per direction, each vehicle counted once
- Annotated MP4 output and `output/crossings.csv` event log
- CLI options for model size, confidence, line position

## Architecture
```mermaid
flowchart LR
  V[Video / camera] --> Y[YOLOv8 detection]
  Y --> B[ByteTrack IDs]
  B --> L{centre crossed line?}
  L -- yes, first time --> C[Counts by class + direction]
  C --> O1[Overlay video]
  C --> O2[crossings.csv]
```

## Getting started
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt     # yolov8n.pt downloads on first run
```

## Usage
```bash
python count_vehicles.py --source traffic.mp4 --line 0.6 --save output/annotated.mp4
python count_vehicles.py --source 0 --model yolov8s.pt
```

## Project structure
```
count_vehicles.py    detection, tracking, counting, output
output/              annotated video + crossings.csv (git-ignored)
```

## Design decisions
- **Tracking before counting**: counting detections per frame would count the same car dozens of times.
- **Sign change of (y − line)** between consecutive positions detects crossings robustly even at low FPS where a car jumps several pixels.
- A set of counted IDs guarantees each vehicle is counted once even if it wobbles on the line.
- Model size is a flag so the same script runs on a laptop (n) or a GPU (s/m).

## Testing
Manual: count vehicles by hand in a 2-minute clip and compare with the script's totals.

## Results
<!-- TODO: fill with your own measurements after running the project -->
| Metric | Value |
|---|---|
| Test clip | _TODO_ |
| Manual count | _TODO_ |
| Script count | _TODO_ |
| Count accuracy | _TODO_ |
| FPS (model, device) | _TODO_ |

## Challenges & what I learned
<!-- TODO: write 3–4 bullets in your own words: what broke, how you debugged it, what you'd do differently.
     Interviewers ask about this section more than any other. -->
-
-
-

## Future work
- Speed estimation from two lines + known distance
- Multiple counting lines / lanes
- Live dashboard (Streamlit) with hourly charts

## Related
Part of my [embedded & AI project collections](https://github.com/YOUR_GITHUB_USERNAME/raspberry-pi-iot-projects): [Arduino](https://github.com/YOUR_GITHUB_USERNAME/arduino-projects) · [Raspberry Pi & IoT](https://github.com/YOUR_GITHUB_USERNAME/raspberry-pi-iot-projects) · [AI & ML](https://github.com/YOUR_GITHUB_USERNAME/ai-ml-projects)

## License
MIT
