We’ll do it **incrementally, but every increment must be runnable**. No six-layer architecture diagram where half the boxes are decorative rectangles. The final reference already gives us the intended stack: RT-DETRv2-S + ByteTrack at the edge, FastAPI/PostgreSQL/Redis/WebSocket in the backend, and React/TypeScript/Tailwind on the dashboard. SIH_AttendanceSystem_Final_Tech…

## The plan

We'll build this in **7 milestones**:

```
M1  Camera → AI detection
          ↓
M2  AI → attendance calculation
          ↓
M3  Edge → FastAPI
          ↓
M4  FastAPI → Database
          ↓
M5  Backend → Live Dashboard
          ↓
M6  Offline queue + evidence + equipment
          ↓
M7  Demo hardening + recording
```

The important rule:

> **We don't move to the next milestone until the previous one actually works.**

---

# M1. Camera → AI

First, completely ignore React, PostgreSQL, Redis, Docker, etc.

We make this work:

```
Video / Webcam / RTSP
          ↓
      OpenCV
          ↓
   RT-DETRv2-S
          ↓
   Person detections
          ↓
    Bounding boxes
```

The application should open a video and show something like:

```
┌──────────────────────────────┐
│                              │
│       ┌─────┐                │
│       │person│               │
│       └─────┘                │
│                  ┌─────┐     │
│                  │person│     │
│                  └─────┘     │
│                              │
└──────────────────────────────┘

Persons detected: 17
Inference: 42 ms
FPS: 23.8
```

### Input abstraction

We'll support three modes:

```
--source video.mp4
--source webcam
--source rtsp://...
```

So you can develop with an ordinary video file and later demonstrate an actual camera.

This matches the architecture's CCTV/RTSP → OpenCV/GStreamer ingestion design. SIH_AttendanceSystem_Final_Tech…

---

# M2. Detection → Attendance

Detection alone isn't enough.

If the same person appears in 500 frames, we obviously don't want:

```
500 people
```

because computers are very literal creatures.

So:

```
RT-DETRv2-S
      ↓
Person detections
      ↓
ByteTrack
      ↓
Track IDs
      ↓
Unique/current people
      ↓
Temporal validation
      ↓
Attendance
```

For example:

```
Expected trainees:       30
Current detected:        23
Attendance:              76.7%
Confidence:              94%
Observation window:      30 sec
```

Then our first rule engine:

```
if attendance < threshold:    status = "ALERT"else:    status = "COMPLIANT"
```

But we **shouldn't trigger an alert because one frame temporarily shows 20 people**.

Instead:

```
Frame 1     22
Frame 2     21
Frame 3     23
Frame 4     22
Frame 5     22
...
```

Then:

```
Sustained attendance = 22
```

Your technical reference specifically calls for temporal + confidence validation and sustained discrepancy detection. SIH_AttendanceSystem_Final_Tech…

---

# M3. Edge → Backend

Once the local AI works, we create the first real backend.

Architecture:

```
EDGE SERVICE
     │
     │ POST /api/v1/events
     ▼
 FASTAPI
```

The edge sends something like:

```
{
  "centre_id": "TC-001",
  "camera_id": "CAM-01",
  "event_type": "attendance",
  "expected": 30,
  "actual": 22,
  "percentage": 73.3,
  "confidence": 0.94,
  "status": "ALERT",
  "timestamp": "2026-10-05T10:30:21Z"
}
```

Now we have the crucial transition:

```
AI result
   ↓
actual HTTP request
   ↓
actual backend
```

No hardcoded dashboard nonsense.

---

# M4. Backend → Database

Then PostgreSQL.

Initial tables should be deliberately small:

```
centres
──────────────
id
name
location
expected_attendance
status

cameras
──────────────
id
centre_id
name
source
status

ai_events
──────────────
id
centre_id
camera_id
event_type
expected_value
actual_value
confidence
timestamp

alerts
──────────────
id
centre_id
type
severity
message
status
created_at

evidence
──────────────
id
event_id
file_path
timestamp
```

The final backend reference calls for centres, schedules, attendance, equipment, alerts and audit records in PostgreSQL. SIH_AttendanceSystem_Final_Tech…

For the first local version, we can even start with SQLite if PostgreSQL becomes a setup headache, then switch to PostgreSQL once the pipeline is stable.

**The AI should not care which database is underneath it.**

---

# M5. Backend → Live Dashboard

Now we finally build React.

The dashboard doesn't calculate attendance.

It simply consumes backend state.

```
                 ┌──────────────┐
                 │ PostgreSQL   │
                 └──────┬───────┘
                        │
                     FastAPI
                        │
                ┌───────┴────────┐
                │                │
              REST           WebSocket
                │                │
                └───────┬────────┘
                        ↓
                   React App
```

Your dashboard will have roughly:

### Overview

```
┌─────────────────────────────────────────────────────┐
│ TRAINING CENTRE MONITORING                          │
├──────────┬──────────┬──────────┬───────────────────┤
│ Centres  │ Compliant│ Alerts   │ Offline           │
│   24     │    19    │    4     │      1            │
└──────────┴──────────┴──────────┴───────────────────┘

CENTRES

TC-001     96%       24/25       🟢
TC-002     67%       20/30       🔴
TC-003     92%       23/25       🟢
TC-004     81%       17/21       🟡
```

Click TC-002:

```
┌──────────────────────────────────────────────────────┐
│ TC-002                           🔴 ATTENDANCE ALERT │
├────────────────────────┬─────────────────────────────┤
│                        │ Expected       30            │
│      CAMERA            │ Detected       20            │
│      PREVIEW           │ Attendance     66.7%         │
│                        │ Confidence     94%           │
│                        │                             │
│                        │ Duration       03:12         │
├────────────────────────┴─────────────────────────────┤
│ Alert: Sustained attendance discrepancy              │
│                                                      │
│ [ View Evidence ]                                    │
└──────────────────────────────────────────────────────┘
```

The frontend reference explicitly calls for centre overview, live occupancy, attendance analytics, alerts, equipment status, evidence viewer and historical reports. SIH_AttendanceSystem_Final_Tech…

---

# M6. Offline mode

This is where the prototype becomes genuinely interesting.

Edge shouldn't do:

```
Internet unavailable
      ↓
ERROR
      ↓
AI dies
```

Instead:

```
             INTERNET
                │
          available?
          /          \
        YES           NO
         │             │
         ▼             ▼
      FastAPI       Local Queue
                       │
                       │
                 Internet returns
                       │
                       ▼
                     SYNC
                       │
                       ▼
                    FastAPI
```

For example:

```
10:00  ALERT generated
10:01  ALERT generated
10:02  Internet disconnected
10:03  ALERT generated → local queue
10:04  ALERT generated → local queue
10:05  Internet restored
10:05  2 events synchronized
```

Dashboard:

```
EDGE STATUS

🟢 AI PROCESSING
🟡 NETWORK: OFFLINE
📦 QUEUED EVENTS: 2
```

Then:

```
🟢 NETWORK: ONLINE
✓ 2 EVENTS SYNCHRONIZED
```

Your deployment design explicitly defines local storage/queue followed by encrypted event synchronization. SIH_AttendanceSystem_Final_Tech…

---

# M7. Equipment detection

Only after attendance is stable.

Then:

```
RT-DETRv2-S
     │
     ├── person
     ├── machine
     ├── workbench
     └── chair
```

For example:

```
Centre inventory:

Machines       6
Workbenches    10
Seats          30
```

AI:

```
Detected:

Machines       5   ❌
Workbenches    10  ✓
Seats          30  ✓
```

Backend:

```
INFRASTRUCTURE ALERT

1 machine missing
Severity: Medium
```

Your research defines this exact expected-vs-detected infrastructure logic. Edge-AI-Context-with-problem-st…

---

# The actual project architecture

After all seven stages:

```
                    TRAINING CENTRE
                         │
                  CCTV / Webcam
                         │
                         ▼
                ┌─────────────────┐
                │   EDGE SERVICE  │
                │                 │
                │ OpenCV/GStreamer│
                │       ↓         │
                │ RT-DETRv2-S     │
                │       ↓         │
                │   ByteTrack     │
                │       ↓         │
                │ Attendance      │
                │ Equipment       │
                │ Rules           │
                │       ↓         │
                │ Local Queue     │
                └────────┬────────┘
                         │
                  JSON AI EVENTS
                         │
                         ▼
                ┌─────────────────┐
                │    FASTAPI      │
                │                 │
                │ Authentication  │
                │ Validation      │
                │ Rules           │
                │ Alert Service   │
                └───────┬─────────┘
                        │
             ┌──────────┼──────────┐
             ▼          ▼          ▼
        PostgreSQL    Redis      MinIO
             │          │          │
             └──────────┼──────────┘
                        │
                  WebSocket/API
                        │
                        ▼
                ┌─────────────────┐
                │     REACT       │
                │    DASHBOARD    │
                │                 │
                │ Overview        │
                │ Centres         │
                │ Alerts          │
                │ Analytics       │
                │ Evidence        │
                └─────────────────┘
```

That is essentially the architecture you've already documented, but now we're going to make it **actually execute**. SIH_AttendanceSystem_Final_Tech…

---

# What we should build first

I would **not start with the dashboard**.

Start here:

### STEP 1

```
video.mp4
   ↓
OpenCV
   ↓
RT-DETRv2-S
   ↓
person boxes
```

### STEP 2

```
person boxes
   ↓
ByteTrack
   ↓
track IDs
   ↓
count
```

### STEP 3

```
count
   ↓
expected count
   ↓
attendance %
   ↓
alert
```

### STEP 4

```
alert
   ↓
FastAPI
```

Only once **that entire chain works**, we start React.

---

## One important practical decision

For the **first version**, I recommend:

```
Development machine
├── Python edge service
├── FastAPI
├── PostgreSQL
├── Redis
└── React
```

all running locally.

**Not Jetson yet.**

We prove the software architecture on a normal laptop first. Then we optimize/deploy the edge service to Jetson later. Your reference architecture already treats NVIDIA Jetson/GPU as the edge hardware target, while the actual inference stack is exportable through ONNX/TensorRT. SIH_AttendanceSystem_Final_Tech…

Trying to debug AI + RTSP + Jetson drivers + Docker + PostgreSQL + WebSockets simultaneously is an excellent way to spend two days discovering that one USB driver is angry.

---

# Our first concrete milestone

When we finish **Milestone 1**, you should be able to run:

```
python edge/main.py --source demo.mp4
```

and get:

```
Camera: demo.mp4
Model: RT-DETRv2-S
FPS: 21.4
Persons: 18
Inference: 46 ms
```

with actual bounding boxes over the video.

Then we'll make that output produce:

```
{
  "type": "attendance",
  "expected": 25,
  "actual": 18,
  "percentage": 72.0,
  "status": "ALERT"
}
```

Then that JSON will travel through the actual backend and eventually appear on the dashboard.

**That is the first thing we should implement.** Once that works, the rest is mostly engineering around a proven core rather than building a beautiful hallucination.