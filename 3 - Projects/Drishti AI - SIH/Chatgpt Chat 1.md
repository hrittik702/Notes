Yes. **This is exactly the right move**, and frankly it is much stronger than submitting a polished frontend that merely _pretends_ to be an AI monitoring system. Judges can smell a fake demo from several kilometers away.

From the discussions in this SIH project, the system you are actually building is:

> **CCTV → Edge AI → attendance/equipment validation → discrepancy detection → backend → live dashboard → evidence/alerts**

That is also consistent with the final technical reference you prepared: RT-DETRv2-S + ByteTrack at the edge, FastAPI/PostgreSQL/Redis on the backend, and React/WebSocket for the dashboard. SIH_AttendanceSystem_Final_Tech…

And your problem research explicitly calls for an **end-to-end demonstrator**, including normal operation, attendance mismatch, missing equipment, and offline synchronization. Edge-AI-Context-with-problem-st…

## My recommendation: build a real vertical slice

Don't try to build the entire production system first.

Build **one complete working path**:

```
                TRAINING CENTRE
                     │
                     ▼
              CCTV / Webcam
                     │
                     ▼
             RTSP / Video File
                     │
                     ▼
              EDGE AI SERVICE
        ┌─────────────────────────┐
        │ RT-DETRv2-S             │
        │ Person Detection        │
        │ ByteTrack               │
        │ Attendance Counting     │
        │ Temporal Validation     │
        │ Discrepancy Rules       │
        └────────────┬────────────┘
                     │
              JSON AI Events
                     │
                     ▼
              FASTAPI BACKEND
        ┌─────────────────────────┐
        │ Authentication          │
        │ Event Validation        │
        │ Compliance Rules        │
        │ Alert Generation        │
        │ PostgreSQL               │
        │ Redis / Queue            │
        └────────────┬────────────┘
                     │
                  WebSocket
                     │
                     ▼
              REACT DASHBOARD
        ┌─────────────────────────┐
        │ Centre Status            │
        │ Live Attendance          │
        │ Alerts                   │
        │ Camera Status            │
        │ Evidence                 │
        │ Analytics                │
        └─────────────────────────┘
```

This is almost exactly the architecture you've already defined: CCTV/RTSP → Edge AI → local validation/queue → central API/DB → dashboard. SIH_AttendanceSystem_Final_Tech…

### The critical difference

**Every arrow should actually work.**

Not:

> Camera → [fake AI animation] → [hardcoded 23 students] → Dashboard

But:

> Camera → actual frames → actual detector → actual count → actual API request → actual database record → actual dashboard update.

That distinction is extremely valuable in an SIH evaluation.

---

# 1. What I would build first

### Phase 1: Attendance pipeline

Forget equipment for the first working version.

Get this working:

```
Camera
  ↓
Frame
  ↓
RT-DETRv2-S
  ↓
Person detections
  ↓
ByteTrack
  ↓
Unique/current people
  ↓
Temporal validation
  ↓
Attendance event
  ↓
FastAPI
  ↓
PostgreSQL
  ↓
WebSocket
  ↓
Dashboard
```

Your final technical design already specifies RT-DETRv2-S for person/equipment detection and ByteTrack for persistent tracking IDs. SIH_AttendanceSystem_Final_Tech…

For the prototype, I would make the camera input abstraction:

```
CameraInput
 ├── Webcam
 ├── VideoFile
 └── RTSP
```

So you can initially run:

```
laptop webcam
```

or

```
sample_training_center.mp4
```

without needing an actual CCTV installation.

Then switch to:

```
rtsp://camera-ip/stream
```

when demonstrating the architecture.

That's much smarter than making your entire demo dependent on an RTSP camera behaving nicely. Cameras, like most things humans manufacture, occasionally decide that today is the day they stop cooperating.

---

# 2. The edge service should be a separate service

Don't dump AI code directly into FastAPI.

Use something like:

```
project/
│
├── edge/
│   ├── camera/
│   ├── inference/
│   ├── tracking/
│   ├── attendance/
│   ├── equipment/
│   ├── rules/
│   ├── evidence/
│   └── uploader/
│
├── backend/
│   ├── api/
│   ├── models/
│   ├── services/
│   ├── database/
│   ├── websocket/
│   └── auth/
│
├── dashboard/
│   ├── pages/
│   ├── components/
│   ├── charts/
│   └── services/
│
└── docker-compose.yml
```

The edge process should produce structured events like:

```
{
  "centre_id": "TC-001",
  "camera_id": "CAM-01",
  "timestamp": "2026-10-05T10:32:14Z",
  "event_type": "attendance",
  "expected_count": 30,
  "detected_count": 22,
  "attendance_percentage": 73.3,
  "confidence": 0.94,
  "status": "ALERT"
}
```

Then the backend doesn't care how the AI arrived at `22`.

That's important architectural separation.

---

# 3. Don't send video to the backend

This is one of the strongest parts of your solution.

Your research explicitly defines the edge device as doing the heavy processing and sending compact events rather than raw video. Edge-AI-Context-with-problem-st…

So:

```
❌ Camera → Internet → Server → AI
```

Instead:

```
✅ Camera
      ↓
   Edge AI
      ↓
  {count:22}
      ↓
   Internet
      ↓
   Backend
```

The final deployment architecture also specifies local storage/queue and encrypted event synchronization when connectivity is available. SIH_AttendanceSystem_Final_Tech…

This gives you a **very good demo moment**:

### Turn internet OFF.

Dashboard stops receiving events.

Edge continues processing.

Events go into:

```
LOCAL QUEUE
```

Turn internet back ON.

Then:

```
LOCAL QUEUE
      ↓
SYNC
      ↓
FASTAPI
      ↓
POSTGRESQL
      ↓
DASHBOARD
```

That demonstrates that "offline-first" isn't just another decorative bullet point in the PPT.

---

# 4. The dashboard should show actual AI output

The dashboard shouldn't just show:

> Centre A: 96%  
> Centre B: 67%  
> Centre C: 92%

because those numbers could have been typed by your grandmother.

It should show live information such as:

### Centre overview

|Centre|Attendance|Expected|Actual|Infrastructure|Status|
|---|---|---|---|---|---|
|TC-001|96%|25|24|6/6|🟢 Normal|
|TC-002|67%|30|20|6/6|🔴 Alert|
|TC-003|92%|25|23|5/6|🟡 Infra|

And when the AI detects the issue:

```
🔴 ATTENDANCE ALERT

Centre: TC-002
Expected: 30
Detected: 20
Attendance: 66.7%

Duration: 02:34
Confidence: 94%

[View Evidence]
```

The final frontend reference already calls for centre views, alerts, evidence, filters, analytics and live WebSocket updates. SIH_AttendanceSystem_Final_Tech…

---

# 5. Add the camera feed to the demo

This is where the prototype becomes much more convincing.

Have the dashboard display:

```
┌──────────────────────────────────────────────────────┐
│ TC-002                                      🔴 ALERT │
├───────────────────────────┬──────────────────────────┤
│                           │ Attendance               │
│     LIVE CAMERA           │                          │
│                           │ 20 / 30                  │
│  [AI bounding boxes]      │ 66.7%                    │
│                           │                          │
│                           │ Expected: 30             │
│                           │ Detected: 20             │
├───────────────────────────┴──────────────────────────┤
│ Alert: Attendance below configured threshold          │
│ Duration: 02:34                                       │
│ Confidence: 94%                                       │
└───────────────────────────────────────────────────────┘
```

The video itself can remain local to the edge.

The dashboard can receive either:

- a low-resolution preview stream, or
- periodic annotated snapshots,
- while **the compliance pipeline itself uses only metadata**.

That lets you demonstrate AI visually without violating your privacy architecture.

---

# 6. Evidence is important

Your final backend architecture includes MinIO/S3 for evidence objects and an evidence link flowing toward the dashboard. SIH_AttendanceSystem_Final_Tech…

Implement a simplified version.

When an alert is generated:

```
Attendance < threshold
        ↓
Capture evidence frame
        ↓
Blur/obscure faces if required
        ↓
Store locally / MinIO
        ↓
Attach evidence_id
        ↓
Dashboard
```

Then the judge clicks:

**View Evidence**

and sees the frame that caused the alert.

That is much more persuasive than another graph.

---

# 7. Equipment detection should be Phase 2

This is where I'd push back against trying to do everything immediately.

Person detection is comparatively easy because pretrained models already know `person`.

Equipment detection is different.

You need:

```
machine
workbench
chair
seat
specific sanctioned equipment
```

Your own research recognizes this problem and suggests custom images/annotations for equipment. Edge-AI-Context-with-problem-st…

So I would build:

### MVP-1

**Attendance**

```
Person detection
+
ByteTrack
+
Expected vs detected
+
Alert
```

### MVP-2

**Equipment**

```
Equipment detector
+
Inventory configuration
+
Expected vs detected
+
Missing equipment alert
```

### MVP-3

**Operational resilience**

```
Offline queue
+
Sync
+
Camera health
+
Evidence
```

This gives you a real system even if equipment detection takes longer than expected.

---

# 8. Your demo video should tell a story

Don't make a 15-minute screen recording of developers clicking buttons. Humanity has suffered enough PowerPoint presentations already.

Make a **3-5 minute technical demo**.

### 0:00–0:20

Show the problem.

```
Training Centre CCTV
        ↓
Passive footage
        ↓
No continuous verification
```

Then:

> "Our system converts existing CCTV into continuous compliance monitoring."

### 0:20–1:00

Show the actual camera.

Person detection boxes appear.

Show:

```
Detected persons: 24
Expected: 25
Attendance: 96%
```

Dashboard changes to:

🟢 **COMPLIANT**

---

### 1:00–1:45

Introduce the problem scenario.

Remove/hide several people from the video.

AI changes:

```
Expected: 25
Detected: 16
Attendance: 64%
```

Dashboard automatically changes:

🔴 **ATTENDANCE ALERT**

Then click:

**View Evidence**

and show the evidence frame.

---

### 1:45–2:30

Equipment scenario.

Show:

```
Expected machines: 6
Detected machines: 5
```

Dashboard:

🟡 **INFRASTRUCTURE ALERT**

---

### 2:30–3:10

This is the part I'd absolutely include.

Disconnect internet.

Show:

```
NETWORK: OFFLINE

AI STATUS: RUNNING

Events queued: 7
```

Reconnect.

```
SYNCING...
7 EVENTS SYNCHRONIZED
```

Dashboard updates.

That demonstrates the low-bandwidth/offline architecture described in your design. SIH_AttendanceSystem_Final_Tech…

---

### 3:10–3:40

Show architecture briefly:

```
CCTV
 ↓
EDGE AI
 ↓
LOCAL VALIDATION
 ↓
EVENT
 ↓
FASTAPI
 ↓
POSTGRESQL
 ↓
WEBSOCKET
 ↓
DASHBOARD
```

Then finish with:

> **"Raw video stays at the centre. Only compliance events leave the edge."**

That is a very clean closing statement.

---

# 9. Put the demo link in the PPT

**Absolutely.**

But don't simply put:

> Demo: Google Drive

Make it visually obvious:

### WORKING PROTOTYPE

**Live System Demonstration**

`Camera → Edge AI → Backend → Dashboard`

**▶ Watch 3:42 Demo**

And hyperlink the text/button to the Drive video.

I'd also put a small QR code if the SIH PPT format allows it.

Even better:

```
┌─────────────────────────────┐
│      WORKING PROTOTYPE      │
│                             │
│       ▶ WATCH DEMO          │
│                             │
│       [ QR CODE ]           │
│                             │
│ Edge AI → API → Dashboard   │
└─────────────────────────────┘
```

The point isn't that judges _must_ watch it. The point is that you're making verification effortless.

---

# 10. There is one important change from your earlier research

Your earlier research mentions YOLOv8 as the possible detector. Edge-AI-Context-with-problem-st…

But your **final technical stack has moved to RT-DETRv2-S**. SIH_AttendanceSystem_Final_Tech…

I would **not mix these in the implementation**.

Use:

> **RT-DETRv2-S + ByteTrack**

throughout the actual prototype and PPT.

Otherwise a judge who asks:

> "Are you using YOLO or RT-DETR?"

gets to watch the team collectively discover that documentation is a thing.

---

# 11. What I would NOT build right now

Don't waste your remaining time on:

- Kubernetes
- multi-region deployment
- fancy microservices
- production-grade authentication
- Grafana dashboards
- complicated Celery pipelines
- perfect mobile responsiveness
- 15 different equipment classes
- training a huge custom model
- facial recognition
- biometric identity matching

Your architecture can **show these as future scalability components**, but the prototype doesn't need them.

The final architecture already positions Kubernetes as future scale, while Docker, FastAPI, PostgreSQL, Redis and the edge runtime are the practical core. SIH_AttendanceSystem_Final_Tech…

---

# 12. The prototype I would target

If we define "done" properly, I'd use this checklist:

### AI

- [ ] Camera/video input
- [ ] RT-DETRv2-S inference
- [ ] Person detection
- [ ] ByteTrack
- [ ] Stable counting
- [ ] Confidence score
- [ ] Temporal validation
- [ ] Attendance calculation

### Edge

- [ ] Centre configuration
- [ ] Expected attendance
- [ ] Rule engine
- [ ] Alert generation
- [ ] Local event queue
- [ ] Offline mode
- [ ] Evidence capture

### Backend

- [ ] FastAPI
- [ ] PostgreSQL
- [ ] Event ingestion API
- [ ] Alert API
- [ ] Centre API
- [ ] WebSocket
- [ ] Authentication/RBAC basics

### Dashboard

- [ ] Centre overview
- [ ] Live attendance
- [ ] Alert feed
- [ ] Camera status
- [ ] Evidence viewer
- [ ] Attendance analytics
- [ ] Infrastructure status
- [ ] Offline/sync status

### Demo

- [ ] Normal centre
- [ ] Attendance mismatch
- [ ] Equipment mismatch
- [ ] Offline sync
- [ ] Actual camera footage
- [ ] Actual AI detections
- [ ] Actual backend events
- [ ] Actual dashboard updates

If you achieve **that**, you don't merely have a UI prototype.

You have a credible **end-to-end proof of concept**.

And that is exactly what I would want sitting behind the PPT.

## One architectural principle I'd insist on

Make the prototype **event-driven**, even if you're running everything on one laptop.

```
AI
 │
 │ AI Event
 ▼
FastAPI
 │
 ├── PostgreSQL
 │
 ├── Redis
 │
 └── WebSocket
          │
          ▼
      Dashboard
```

That way, later you can replace:

```
Laptop webcam
```

with:

```
Jetson + RTSP CCTV
```

without rewriting the backend/dashboard.

Your final technical reference already follows this separation: edge events enter FastAPI, validation/rules operate centrally, events are stored, and WebSocket pushes live state to the dashboard. SIH_AttendanceSystem_Final_Tech…

### Bottom line

**Yes, build the working prototype and record the demo.**

But don't build "the whole system."

Build a **real end-to-end vertical slice first**, prove:

> **Camera → AI → Event → Backend → Database → Dashboard**

Then add equipment, evidence, offline sync, and polish.

That gives you something much more valuable than a beautiful frontend: **a judge can watch the video and see that the architecture in your PPT actually exists.**