# SIH26190 — M1: Real Camera Input + Edge AI Processing

## Overview

Implement the first milestone (M1) of the SIH26190 Digital Monitoring / Attendance System prototype: `USB Camera / Video File → Frame Capture → Preprocessing → RT-DETRv2-S Person Detection → Live Annotated Video Output`.

The existing frontend application (React + Vite dashboard with 83 automated tests) will be preserved in its entirety without breaking existing pages, components, or styles.

---

## User Review Required

IMPORTANT

**Model Selection**: We are using the official **RT-DETRv2-S** architecture (`PekingU/rtdetr_v2_r18vd` via Hugging Face `transformers` PyTorch backend), matching our SIH technical architecture specification. No YOLO or fake mock detections will be used.

**Camera Support**: The system uses OpenCV to connect directly to physical USB video capture devices (`/dev/video0`, `/dev/video1`, etc.) with fallback to video files for offline/bench testing. Clear, descriptive errors are reported if a camera index is not accessible.

**Edge Service Isolation**: The edge processing pipeline is contained entirely in a dedicated `edge/` module with its own `requirements-edge.txt`, leaving the `Frontend/` folder unmodified except for an optional developer test route if desired.

---

## Open Questions

- None blocking at this stage. All requirements, fallback mechanisms, and CLI flags are strictly mapped from the prompt.

---

## Proposed Architecture & File Changes

text

SIH PROTOTYPE/

│

├── Frontend/                           # [PRESERVE] Existing React dashboard (no deletions)

│   └── ...

│

├── edge/                               # [NEW] Edge AI Processing Service

│   ├── __init__.py

│   ├── config.py                       # Dataclass for configuration (CLI args & env vars)

│   ├── camera/

│   │   ├── __init__.py

│   │   ├── base.py                     # Base CameraSource abstract class (read, release, properties)

│   │   ├── usb_camera.py               # USBCamera with OpenCV, configurable index, resolution, FPS

│   │   └── video_file.py               # VideoFile fallback for testing & demo videos

│   │

│   ├── inference/

│   │   ├── __init__.py

│   │   ├── model_loader.py             # RT-DETRv2-S loader (HF Transformers / local weights / error reporting)

│   │   └── detector.py                 # PersonDetector filtering class 0 ('person') and confidence threshold

│   │

│   ├── processing/

│   │   ├── __init__.py

│   │   ├── annotator.py                # OpenCV HUD & bounding box drawer (PERSON <conf>, FPS, Latency, Count)

│   │   └── pipeline.py                 # End-to-end frame processing, telemetry, and structured event generator

│   │

│   ├── tests/

│   │   └── test_edge_pipeline.py       # Standalone runnable assert-based check (no heavyweight frameworks)

│   └── main.py                         # CLI entry point (--source, --camera-index, --confidence, --no-display, etc.)

│

├── models/                             # [NEW] Directory for local checkpoints / weight caching

├── requirements-edge.txt               # [NEW] Python dependencies for edge service

└── README.md                           # [NEW] Root documentation for setup, CLI usage, and camera troubleshooting

---

### Component Breakdown

#### 1. Configuration & CLI (`edge/config.py`, `edge/main.py`)

- Parse CLI arguments and environment variables:
    - `--source`: `usb` (default) or `video`
    - `--camera-index`: int (default `0`)
    - `--video-path`: str (path to video file)
    - `--width`: int (default `1280`)
    - `--height`: int (default `720`)
    - `--fps`: int (target capture FPS, default `30`)
    - `--model-path`: str (default `PekingU/rtdetr_v2_r18vd` or local path / `MODEL_PATH` env var)
    - `--confidence`: float (default `0.40`)
    - `--device`: `cpu` or `cuda` (auto-detected)
    - `--no-display`: boolean flag to run headless (without `cv2.imshow`)
    - `--save-output`: optional path to save annotated MP4 video
- Key bindings: `q` and `ESC` to quit gracefully.

#### 2. Camera Input Layer (`edge/camera/base.py`, `edge/camera/usb_camera.py`, `edge/camera/video_file.py`)

- `CameraSource` interface:
    - `read() -> (bool, np.ndarray)`
    - `release() -> None`
    - `get_properties() -> dict`
- `USBCamera`:
    - Opens `cv2.VideoCapture(camera_index)`
    - Sets width, height, FPS
    - Verifies device is opened; raises descriptive error: `ERROR: Unable to open USB camera at index X. Available camera indexes should be checked.`
    - Handles transient frame drop / failure gracefully with retry logic
    - Context manager support (`with USBCamera(...) as cam:`) for safe resource cleanup
- `VideoFile`:
    - Opens video file for benchmark / testing
    - Loops video when finished if desired for continuous testing
- Architecture open for future `RTSPCamera` / `IPCamera`.

#### 3. RT-DETRv2-S Inference Layer (`edge/inference/model_loader.py`, `edge/inference/detector.py`)

- `ModelLoader`:
    - Loads RT-DETRv2-S using Hugging Face `transformers` (`RTDetrV2ForObjectDetection`, `RTDetrImageProcessor`) or local PyTorch/ONNX checkpoints
    - Validates model availability; provides explicit error messages if model weights are missing or corrupt
- `PersonDetector`:
    - Converts OpenCV BGR frame to RGB PIL/Tensor
    - Executes model inference with `torch.no_grad()`
    - Post-processes logits and bboxes to original frame dimensions
    - Filters strictly for `label == "person"` (COCO class 0) with confidence >= threshold
    - Produces structured detection list: `[{"class": "person", "confidence": float, "bbox": [x1, y1, x2, y2]}]`

#### 4. Processing Pipeline & Annotation (`edge/processing/annotator.py`, `edge/processing/pipeline.py`)

- `Annotator`:
    - Draws high-contrast bounding boxes around detected persons: `PERSON {conf:.2f}`
    - Renders top/bottom HUD overlay:
        - `FPS: {fps:.1f}`
        - `Detected Persons: {count}` (strict M1 terminology)
        - `Inference: {latency_ms:.1f}ms`
        - `Camera: USB {index}`
        - `Model: RT-DETRv2-S`
        - `Status: PROCESSING`
- `ProcessingPipeline`:
    - Coordinates camera capture, inference, annotation, and structured event generation
    - Computes real running FPS (moving average) and exact inference latency per frame
    - Generates structured event dictionary ready for future FastAPI / WebSocket ingestion:
        
        json
        
        {
        
          "camera_id": "CAM-01",
        
          "timestamp": "2026-10-05T14:25:00.123456Z",
        
          "detected_persons": 3,
        
          "detections": [...],
        
          "fps": 21.4,
        
          "inference_ms": 45.8
        
        }
        

#### 5. Runnable Self-Check Test (`edge/tests/test_edge_pipeline.py`)

- Following lazy senior dev principles (`RULE[user_global]`): ONE runnable check file with assert-based testing (no extra test frameworks):
    1. Tests camera abstraction and error reporting for invalid camera index
    2. Tests VideoFile / dummy frame pipeline end-to-end
    3. Tests detector output format and person filtering logic
    4. Tests HUD annotation drawing without mutating original frame dimensions

#### 6. Documentation (`README.md`, `requirements-edge.txt`)

- Step-by-step setup instructions using standard `pip` and fast `uv`
- Command-line examples for USB camera and video file
- Camera troubleshooting guide (finding camera indices via v4l2-ctl / /dev/video*, permissions, resolutions)
- Model weight options and architecture explanation

---

## Verification Plan

### Automated Tests

1. **Frontend Integrity**:
    - Run `npm test` in `Frontend/` to ensure all 83 tests pass and zero frontend code is broken.
    - Run `npm run build` to ensure the frontend compiles cleanly.
2. **Edge Pipeline Self-Check**:
    - Run `.venv/bin/python edge/tests/test_edge_pipeline.py` to verify:
        - USB Camera instantiation & error handling
        - Video capture fallback
        - RT-DETRv2-S loading and tensor inference
        - Bounding box calculation & person count
        - Structured event generation

### Manual Verification

1. Run `python edge/main.py --source usb --camera-index 0 --no-display` to verify camera capture and real-time inference on the machine's `/dev/video0`.
2. Run `python edge/main.py --source video --path <test_video> --no-display` to verify video file fallback.
3. Test graceful shutdown via signal (Ctrl+C / Q / ESC) and verify camera device release.