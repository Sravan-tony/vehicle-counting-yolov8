<!-- ironman-theme -->
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2B0000,50:8B0000,100:C62828&height=120&section=header" width="100%" alt="" />

<img src="https://raw.githubusercontent.com/Sravan-tony/Sravan-tony/main/assets/arc-reactor.svg" width="80" alt="Arc reactor" />

<h1>Vehicle Detection, Tracking & Counting (YOLOv8)</h1>

Count cars, bikes, buses and trucks crossing a line in traffic video, with direction and per-vehicle logs.

![Python](https://img.shields.io/badge/-Python-B71C1C?style=flat-square) ![YOLOv8](https://img.shields.io/badge/-YOLOv8-B71C1C?style=flat-square) ![ByteTrack](https://img.shields.io/badge/-ByteTrack-B71C1C?style=flat-square) ![OpenCV](https://img.shields.io/badge/-OpenCV-B71C1C?style=flat-square) ![Computer Vision](https://img.shields.io/badge/-Computer%20Vision-B71C1C?style=flat-square)

</div>

<!-- TODO: record a 10–20 s demo, save it as docs/demo.gif, then add this line here:
![Demo](docs/demo.gif) -->

## Mission briefing · Overview
YOLOv8 detects vehicles and ByteTrack gives each one a persistent ID across frames. A vehicle is counted exactly once when its centre crosses a virtual line; direction (up/down) comes from the sign change. Outputs an annotated video and a CSV of every crossing for traffic analysis.

## Capabilities · Features
- Detection of car / motorbike / bus / truck (COCO classes)
- Multi-object tracking with persistent IDs (ByteTrack)
- Line-crossing counts per class and per direction, each vehicle counted once
- Annotated MP4 output and `output/crossings.csv` event log
- CLI options for model size, confidence, line position

## Systems diagram · Architecture
```mermaid
flowchart TD
  V[Video / camera] --> Y[YOLOv8 detection]
  Y --> B[ByteTrack IDs]
  B --> L{centre crossed line?}
  L -- yes, first time --> C[Counts by class + direction]
  C --> O1[Overlay video]
  C --> O2[crossings.csv]
```

## Boot sequence · Getting started
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt     # yolov8n.pt downloads on first run
```

## Flight controls · Usage
```bash
python count_vehicles.py --source traffic.mp4 --line 0.6 --save output/annotated.mp4
python count_vehicles.py --source 0 --model yolov8s.pt
```

## Blueprint · Project structure
```
count_vehicles.py    detection, tracking, counting, output
output/              annotated video + crossings.csv (git-ignored)
```

## Engineering notes · Design decisions
- **Tracking before counting**: counting detections per frame would count the same car dozens of times.
- **Sign change of (y − line)** between consecutive positions detects crossings robustly even at low FPS where a car jumps several pixels.
- A set of counted IDs guarantees each vehicle is counted once even if it wobbles on the line.
- Model size is a flag so the same script runs on a laptop (n) or a GPU (s/m).

## Diagnostics · Testing
Manual: count vehicles by hand in a 2-minute clip and compare with the script's totals.

## Flight data · Results
<!-- TODO: fill with your own measurements after running the project -->
| Metric | Value |
|---|---|
| Test clip | _TODO_ |
| Manual count | _TODO_ |
| Script count | _TODO_ |
| Count accuracy | _TODO_ |
| FPS (model, device) | _TODO_ |

## Debrief · Challenges & what I learned
<!-- TODO: write 3–4 bullets in your own words: what broke, how you debugged it, what you'd do differently.
     Interviewers ask about this section more than any other. -->
-
-
-

## Next upgrades · Future work
- Speed estimation from two lines + known distance
- Multiple counting lines / lanes
- Live dashboard (Streamlit) with hourly charts

## Other suits · Related
Part of my [embedded & AI project collections](https://github.com/Sravan-tony/raspberry-pi-iot-projects): [Arduino](https://github.com/Sravan-tony/arduino-projects) · [Raspberry Pi & IoT](https://github.com/Sravan-tony/raspberry-pi-iot-projects) · [AI & ML](https://github.com/Sravan-tony/ai-ml-projects)

## License
MIT

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:C62828,50:8B0000,100:2B0000&height=80&section=footer" width="100%" alt="" />

</div>
