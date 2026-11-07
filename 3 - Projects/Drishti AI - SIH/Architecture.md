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