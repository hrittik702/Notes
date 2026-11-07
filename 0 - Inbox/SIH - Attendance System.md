# Executive Summary  
This solution tackles attendance fraud and infrastructure non-compliance in government-funded skilling programmes by real-time video analytics.  The goal is to automatically verify trainee presence and equipment status at dispersed training centres, flagging issues as they occur.  Official guidelines for schemes like PMKVY explicitly envision *CCTV-based command centres* that livestream training sessions and report metrics such as student counts and trainer absence.  By processing camera feeds on-site or with minimal data transmission, the system would cross-check live attendance against submitted logs and detect missing or broken equipment, issuing alerts to scheme monitors.  The design emphasises privacy (no face recognition, only anonymised counts) and low-bandwidth operation.  Key success criteria include high accuracy in person/equipment detection, low false alarm rates, acceptable latency (near real-time), and compliance with Indian privacy law.  Tables below compare architectures and model choices; a mermaid diagram outlines the data flow.  Overall, the system shifts from periodic manual audits to continuous, AI-driven monitoring, reducing leakage and improving trust in training outcomes.

## Problem Interpretation and Objectives  
Government **skilling schemes** (e.g. PMKVY) license many training centres that are audited only occasionally.  The problem statement targets two critical pain-points: *(a)* inflated attendance records (trainees marked present without being there), and *(b)* disappearance or disrepair of approved infrastructure (workbenches, machines, seating).  Both issues waste public funds and undermine scheme credibility.  The objective is an **AI-based video analytics pipeline** that continually scans centre camera feeds to count people and detect equipment, automatically reconciling this with official records.  Real-time alerts (e.g. “reported 30 trainees, only 15 detected” or “NC machine missing”) enable immediate follow-up, rather than discovering problems months later at audits.  This aligns with MSDE’s vision: PMKVY 4.0 mandates a *CCTV Command Centre* for remote monitoring, yielding daily attendance reports and non-compliance alerts.  In short, the system must convert passive CCTV recordings into active compliance monitoring, preserving trainee privacy while boosting accuracy of on-site reporting.

## Stakeholders and User Journeys  
- **Centre Staff (Trainers/Managers):** Operate the training centre and perform routine attendance logging (often via Aadhaar-enabled biometric devices).  They must ensure cameras and systems are working.  Each day, they power up the local analytics workstation, which auto-detects that a class is starting. If the AI flag an attendance mismatch (e.g. many absentees), staff get a notification, allowing them to correct records or address no-shows.  They might also use the dashboard to verify equipment availability before a batch.  
- **Trainees:** For privacy and trust, trainees should be aware the centre uses camera-based counting (with no facial ID).  They benefit from a fair system (cheating peers loses subsidy, which could preserve slots for honest students).  Their “journey” is largely unchanged, but their presence is counted passively.  
- **Scheme Monitors / NSDC/PMU:** Government or third-party monitors access a central dashboard summarising compliance across centres.  They see metrics (attendance rates, equipment status) and get alerts for exceptions.  For example, if Centre X reports 20 trainees but analysis shows >50% no-shows, a scheme monitor is notified.  The monitor can then order virtual/live verification or schedule a special visit.  
- **Auditors/Inspectors:** These officials traditionally conduct periodic audits.  With this system, they use AI-generated “evidence logs” to focus inspections.  E.g., a flagged missing machine triggers a site visit for confirmation.  After visits, inspectors might update inventory records if discrepancies are confirmed.  
- **IT/Network Teams:** Responsible for maintaining connectivity and devices at centres.  They ensure cameras and any edge compute devices (like mini-PCs or inference boxes) are installed, powered and updated.  If network is flaky, they manage data buffering or offline modes.  

Stakeholder journeys emphasize seamless integration: centre staff and monitors see intuitive dashboards with counts and alerts; auditors use flagged data to guide manual checks; IT staff handle deployment and maintenance behind the scenes.

## Data Sources and Privacy/Legal Considerations  
**Data Types:** The system ingests (1) **camera feeds** (live or periodic video from centre CCTV), (2) **attendance logs** submitted by the centre (e.g. AEBAS/biometric records or daily registers), (3) **inventory records** of approved infrastructure (list of machines, benches, seats per centre), and (4) **connectivity/metadata** (timestamps of uploads, signal quality).  Optional data might include **schedule logs** (which classes should be running when) and **power logs** (for camera uptime).  

**Privacy/Legal Context (India):** Video of trainees captures personal data. The Supreme Court’s *Puttaswamy* decision affirms that privacy is “an intrinsic part of the right to life and personal liberty”.  Indian law allows **workplace surveillance** when done openly for safety or operational purposes, but private areas (toilets, changing rooms) must never be monitored.  Under the IT Act, capturing a person’s *private area* without consent is criminalised; our use case (classrooms/workshops) is public and with consent via enrolment, but cameras must be placed only in common training areas.  The new Digital Personal Data Protection Act, 2023 requires a lawful basis (consent or public interest) for processing personal data.  Our design thus *avoids storing or recognizing identity*: it only counts “an anonymous person here” without using facial ID.  Footage is processed locally with only **aggregate counts and event alerts** sent onward, minimising data transfer.  

For example, cameras can blur faces on-device, or immediately discard full images after analysis.  No facial templates or biometric data leave the centre, satisfying the consent principle.  Records of detected presence remain unlinked to names.  By design, the system classifies only “person present” or “equipment present” – this avoids collecting sensitive biometric information.  Overall, the system respects legal restrictions by operating transparently in public spaces for compliance and by treating video-derived counts as non-PII.

## Functional Requirements  
- **Attendance Estimation:** Detect and count the number of trainees present in each session.  Map these counts to time slots and compare against submitted attendance logs (biometric or registers). Support variations (trainees arriving late or leaving early). Possibly categorize roles (trainee vs. trainer) if needed for accuracy.  
- **Equipment Detection:** Identify the presence (and approximate condition) of inventory items: e.g. workbenches, machines, chairs. This is essentially object detection for a known set of classes (as per centre’s sanctioned inventory). The system should flag if any required item is missing or looks disabled (e.g. no person using it for prolonged time or visible damage).  
- **Discrepancy Rules:** Define rules to trigger alerts, for instance: attendance count < reported attendance by a threshold (e.g. 20% difference), equipment count < expected, or a machine idle for entire batch. Rules can be learned or configured per batch schedule.  
- **Alerting and Notification:** On detecting a violation (attendance mismatch or infrastructure gap), automatically log an event and push an alert to the dashboard. Provide evidence such as timestamped snapshot or video clip to support the alert. Alerts should be actionable (e.g. “Centre ABC: 15 of 30 trainees absent on 5 Oct 14:00–16:00”).  
- **Dashboard/Evidence Capture:** A central monitoring dashboard must display attendance trends, equipment status, and alerts across centres. It should allow filters by centre/date and drill-down into evidence (annotated frames or short clips). All data (counts, alerts) should be time-stamped and stored for audit purposes.  
- **Integration with Records:** The system should ingest (or allow manual input of) the centre’s declared schedules and inventory. Detected data is then matched against these records. A web API or data import (e.g. CSV from MIS) can be provided for record updates.  

## Non-Functional Requirements  
- **Latency:** Processing should be near-real-time. Attendance events (e.g. a trainee entering/leaving) should be detected within a few seconds so alerts can be raised the same day. Overall system latency (capture-to-dashboard) under 1–2 minutes is a target.  
- **Bandwidth Efficiency:** Many centres have limited connectivity (often cellular). The solution should minimise uplink usage by sending only lightweight data (counts, flags, or compressed keyframes). Avoid streaming full video to cloud. Design a low-bandwidth mode: e.g. 1 FPS image snap or pre-processed feature stream.  
- **Accuracy:** Detection accuracy should be high enough to trust alerts. As a guide, we aim for >90% precision/recall for person-counting in classroom scenes, and >85% for equipment detection (with manual audit triggers for any doubt). False positives (wrongly reported issues) should be low to avoid alarm fatigue. Models should be benchmarked (see Evaluation Plan).  
- **Robustness:** The system must handle challenging conditions: varied camera quality (low-res CCTV), lighting changes (day/night, glare), occlusions (people overlapping), and background clutter. It should gracefully degrade (e.g. lower frame rate or resolution if needed) rather than failing completely. An explicit requirement is at least 30% detection accuracy in poor light, 80% in normal indoor light.  
- **Edge Compute Constraints:** Rural centres may only have small PCs or embedded devices. Models must run on modest hardware (e.g. CPU or small GPU/accelerator). Memory and power use should be considered. Software should support common edge platforms (e.g. TensorFlow Lite, ONNX Runtime, or OpenVINO).  
- **Storage/Retention:** Raw video need not be stored long-term. Only event logs, metadata, and small evidence clips or snapshots are kept. Define a retention policy (e.g. 90 days of logs, 1-week clips) to limit storage. Centre footage encryption at rest should be ensured.  
- **Security:** All data in transit must be encrypted (TLS). Devices should be authenticated to the central server. Access to dashboard should be role-based. Logs of who viewed what evidence should be kept. The system should protect against tampering (e.g. local hardware should be secured; logs checksummed).  
- **Scalability:** The architecture should handle many centres (hundreds or thousands). The backend should queue and process alerts asynchronously, and the dashboard UI should paginate or cluster data to avoid overload.  

## Architecture Options  

| **Design Option** | **Pros** | **Cons** |
|-------------------|----------|----------|
| **Edge-only** (on-site processing, local dashboard) | Minimal bandwidth (only logs/alerts sent).  Can operate offline, resilient to connectivity issues.  Low central costs (most compute local). | Requires compute hardware at every centre (cost, maintenance).  Updates and model improvements need distributed rollout.  Harder to aggregate cross-centre data in real time (needs periodic uploads). |
| **Hybrid** (on-site analysis + cloud for aggregation) | Balances edge processing with central coordination.  Local AI filters events; central cloud stores data and runs heavier analytics.  Easier to update algorithms in cloud if needed. | Some network usage (upload counts/data).  More complex (coordination between edge and cloud).  Still needs edge devices, though possibly lighter. |
| **Cloud-centric** (stream to cloud for processing) | Centralized management and scaling. No on-site compute hardware beyond cameras. | High bandwidth use (live video), not feasible on rural networks.  Latency higher.  Single point of failure if connectivity drops.  Likely impractical given constraints. |

Mermaid diagram of a hybrid flow: data goes from Center ➜ Edge AI ➜ Central Server ➜ Dashboard (with alerts back to centre).

```mermaid
flowchart LR
    Camera["Centre Camera Feed"] --> EdgeAI["Edge AI Analysis"]
    EdgeAI -->|Attendance count, equipment flags| Central["Central Server/DB"]
    Central --> Dashboard["Monitoring Dashboard"]
    EdgeAI -->|Local Alerts| StaffConsole["Local Centre Console"]
    Central -->|Push Notifications| StaffConsole
```

 *Figure: Example of a training-centre workstation (monitor and PC) that could host the edge analytics and display local alerts. The actual system processes camera feeds here and sends only summary data to the cloud.*  

## Model and Tracking Strategy  
For object detection, we recommend **YOLO-style models** (e.g. YOLOv8) which are state-of-the-art for real-time detection.  YOLO (You Only Look Once) is a family of real-time vision models optimized for speed and edge deployment.  A small variant (YOLOv8n or YOLOv5s) can run on CPU or low-end GPUs, detecting persons and equipment in each frame.  A **multi-object tracker** (e.g. ByteTrack or SORT/DeepSORT) is used to maintain consistent IDs over time, so we count each person once and handle brief occlusions.  ByteTrack achieves state-of-the-art tracking (80.3 MOTA on a benchmark at 30 FPS), improving robustness to missed detections.  

**Tracking and aggregation:**  
- Each detected person is assigned a track; the system increments the attendance count when a new track enters. If a track disappears, it waits several frames to confirm the person left.  In this way transient mis-detections or brief occlusions don’t cause large count errors.  
- We aggregate counts over each class period. For example, only people present for >30 seconds may be counted to avoid counting passers-by.  
- Equipment detection is simpler: static objects (machines, chairs) appear with stable bounding boxes. Absence of an expected object in the scene for the whole session triggers a flag.  
- The system can also apply background subtraction or ROI filtering (e.g. ignore people behind windows) for cleaner counts.  

**Low-bandwidth patterns:**  
- Run inference at reduced frame rate (e.g. 1–2 FPS) or on key frames only.  
- Send only processed data (JSON logs of counts/alerts) rather than raw video.  
- When an alert fires, send a brief encrypted snapshot or short clip for evidence, rather than continuous streaming.  

**Specific Technologies:** Examples include YOLOv8 or YOLOv5 (Darknet/TensorFlow/PyTorch versions), deployed via ONNX or TensorRT for efficiency.  On edge devices, frameworks like OpenVINO or TensorFlow Lite can accelerate performance on CPUs.  For trackers, open-source implementations of ByteTrack (PyTorch) or SORT (C++) can be integrated.  The dashboard can be built with web technologies (e.g. React+Chart.js) and a backend in Node.js/Python using the detection results.

## Evaluation Plan  
**Datasets:** Use sample or simulated footage replicating training centres (classrooms, workshops). If none provided, record some video of a classroom/lab with ~10–50 people and a few machines. Public datasets (e.g. MOT17) can validate tracking on generic crowd videos, but domain-specific testing is best. For equipment, one might compile a small image set of typical training machines.  

**Metrics:**  
- **Attendance Accuracy:** Compare detected count vs. ground truth. Use *precision*, *recall*, *F1-score* or *MAE* (mean absolute error) for counting. For alerts, measure false positives (FP) and false negatives (FN) in detected anomalies. Aim for FP<5%, FN<5%.  
- **Detection Metrics:** Standard object detection *mAP* or *AP@0.5* for person and equipment classes on labelled frames. Trackers can be evaluated by MOTA/IDF1 (as in ByteTrack).  
- **Latency:** Time between actual event (class start, equipment removal) and system alert. Target under 60 seconds.  
- **Bandwidth Use:** Log data transmitted per centre per day in test runs. Should be modest (e.g. <100 KB per day of JSON vs. many MB of video).  

**Test Scenarios:**  
1. **Normal operation:** All trainees present, equipment intact. Expect no alerts (true negative).  
2. **Persistent discrepancy:** E.g. a “dummy attendance” case: only 5 of 30 trainees actually come, but logs show 30. Expect high-accuracy detection of 5 and an alert.  
3. **Intermittent connectivity:** Simulate centre going offline for hours. System should queue alerts locally and sync once online, without losing events.  
4. **Occlusion/Clutter:** Some trainees occlude each other (e.g. tight seating). Measure how often counts drop incorrectly. Use trackers to mitigate.  
5. **Low-light:** Test at dusk or with poor lighting. Check at what illumination level accuracy drops below threshold, and note failure modes.  
6. **Equipment movement:** A machine is moved or covered. Expect detection fails and alert for missing item.  
7. **False alerts:** A trainer walks near a bench. Ensure it doesn’t wrongly count an extra “absent” trainee.  

These tests produce ROC curves for thresholds. The demonstration dataset results should include FP/FN error rates for both attendance and equipment alerts.

## Privacy-Preserving Design Note  
**What is identified:** The system only recognizes generic “person present” and object classes. It does **not** recognize faces or names. It does **not** track personal identities – once a person’s presence is counted, we drop their data if they leave. No face images or biometric templates are stored or transmitted. Equipment is detected as object instances, not tied to individuals. All output is aggregate (counts, yes/no flags) and time-stamped, with no personal labels.  

**What isn’t identified:** The system explicitly avoids facial recognition, gait analysis, or any biometrics. It ignores attributes like gender or clothing (only bounding boxes). It never infers or logs individual identity. The only PII in the system are the centre’s own attendance logs (which exist even without video). These remain separate from video data.  

**Minimising exposure:**  
- All video analysis happens on the fly in RAM; raw frames are not retained beyond immediate processing. If images are saved for alerts, they are automatically blurred to obscure faces.  
- Data minimisation: only essential statistics (counts, equipment presence) are kept.  
- The dashboard never shows raw video – only annotated snapshots. Access to video evidence is restricted to authenticated officials.  
- Compliance with law: Cameras placed only in open training areas, with notices as needed. This meets the “stated purpose” requirement. Trainee consent is assumed via scheme enrolment.  

Overall, the design respects the *spirit* of privacy laws by using video strictly for public-interest monitoring and by removing personal identifiers from stored data.

## MVP Plan (Minimum Viable Product)  
- **Week 1-2: Prototype Detection Pipeline.** Build a simple pipeline: feed sample video into a pre-trained YOLOv8n model, detect “person” and count frames. Generate basic logs of detected count vs. provided attendance CSV.  
  *Deliverable:* CLI demo that prints attendance count and flags mismatches on sample footage.  
- **Week 3: Equipment Detection Module.** Extend pipeline to detect 2–3 classes of equipment (e.g. bench, machine). Use pre-trained weights or fine-tune on a few images. Integrate tracking to reduce flicker.  
  *Deliverable:* Ability to flag if any expected equipment is missing from scene.  
- **Week 4: Dashboard Prototype.** Create a simple web dashboard (e.g. using Flask+HTML or a JavaScript framework) showing centre summaries and any alerts from demo runs. Include sample charts (bar showing expected vs detected, table of flags).  
  *Deliverable:* Clickable demo where clicking an alert shows the evidence image.  
- **Week 5: Low-bandwidth Mode & Privacy Layer.** Implement a mode that throttles frame rate (e.g. process 1fps or snapshots every minute) and only sends JSON “event” packets to a mock server. Add code to blur faces in saved snapshots.  
  *Deliverable:* Demonstration that data volume is reduced and faces are obfuscated.  
- **Week 6: End-to-End Demo Scenario.** Put it all together: simulate a small training session (using prepared videos or a live webcam demo). Show system detecting attendance, generating alerts, and logging them. Finalize sample False Pos/Neg metrics.  
  *Deliverable:* Recorded demo video or live demo run, plus report of model accuracy on test cases.  

**Tech stack:** Python (OpenCV, PyTorch/TensorFlow), Ultralytics YOLO library, ByteTrack code, Flask/React for dashboard, small SQL/NoSQL DB for logs. Docker for packaging. Use lightweight hardware (e.g. Raspberry Pi 4 or Nvidia Jetson Nano) for edge demo if possible, to show performance.

| Task                            | Duration | Team (roles)        |
|---------------------------------|----------|---------------------|
| Video analytics pipeline (models)    | 2 weeks  | 1 ML engineer       |
| Dashboard & backend           | 2 weeks  | 1 full-stack dev    |
| Integration & testing         | 1 week   | ML+Dev             |
| Evaluation & documentation     | 1 week   | ML engineer         |

An **MVP timeline** suggests ~4–6 weeks development with a small team (2–3 people). The main components are model development, edge deployment, and a basic UI.

## Risks, Limitations, and Mitigation  
- **False Alerts:** Inaccurate counts could undermine trust.  *Mitigation:* Tune thresholds; require sustained discrepancy before alert; allow human override; provide “confidence” scores.  Combine camera counts with AEBAS data to cross-validate.  
- **Environment Variability:** Extremely poor lighting or tilted cameras may break detection. *Mitigation:* Set minimum camera standards; include IR lighting if needed; continuously monitor camera health. Provide fallbacks (e.g. if video fails, rely on call validation from guidelines).  
- **Privacy Pushback:** Even aggregate monitoring may concern some trainees. *Mitigation:* Transparency (inform trainees of camera use), emphasise no identity is tracked. Possibly place cameras above eye-line to reduce privacy impact.  
- **Connectivity Outages:** Offline periods risk lost alerts. *Mitigation:* Buffer data on local device and auto-sync when online. Use SMS or local alert lights as interim alerts to centre staff.  
- **Data Security:** On-site devices could be hacked or tampered. *Mitigation:* Harden devices (passwords, encryption), restrict physical access. Send tamper alerts if device offline.  
- **Model Drift:** New camera angles or backgrounds might confuse models. *Mitigation:* Continuously update models with new centre data (federated updates?), perform occasional re-training.  
- **Resource Constraints:** Edge devices might be underpowered. *Mitigation:* Use model quantization (TensorRT, etc.) and pruning. If infeasible, fall back to hybrid/cloud mode for heavier centres.  

By anticipating these risks and incorporating guardrails (thresholds, alerts to admins, encrypted logs), the system can minimise harm while still delivering robust monitoring.

## Recommended Sources  
For further reference, priority should be given to:
- **MSDE/PMKVY Official Documents:** e.g. PMKVY 4.0 Guidelines (quoted above). Other scheme manuals, audit reports, and ministry circulars on attendance monitoring.  
- **Indian Privacy and IT Laws:** Puttaswamy judgement, Digital Personal Data Protection Act 2023, Information Technology Act sections 66E/72A.  Government notifications on CCTV surveillance norms.  
- **Computer Vision Literature:** Key papers and code repos for object detection and tracking. Ultralytics YOLO docs, ByteTrack paper, and benchmarking articles. Open-source model repositories (e.g. Roboflow Universe) for training data.  
- **Connectivity/IoT in Rural India:** Data on typical network speeds and reliability (to set realistic bandwidth constraints). Government reports on rural digital infrastructure.  
- **Privacy-Preserving Analytics:** Studies on anonymised video processing or federated learning (for insights on limits of on-device processing).  

By integrating insights from official schemes and cutting-edge CV research, this plan outlines a viable, legally compliant approach to real-time centre monitoring in India.  

**Sources:** Official MSDE guidelines; Indian privacy law summaries; Ultralytics YOLO docs; ByteTrack paper; and related technical literature.