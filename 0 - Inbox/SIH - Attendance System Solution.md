# Executive Summary  
The Ministry of Skill Development and Entrepreneurship (MSDE) faces **integrity risks** in its large network of government-approved training centres: attendance records often exceed actual physical presence, and certified infrastructure (machines, benches, seats) can be missing or non-functional between inspections.  The proposed solution is an **AI-driven video analytics system** that leverages existing CCTV feeds to **continuously verify attendance and infrastructure compliance**.  By running on affordable edge hardware in near real-time, the system counts people and detects equipment, compares these against centre records, and **flags only genuine discrepancies** on a central dashboard.  Crucially, it is designed to operate under low-bandwidth constraints and with strong **privacy safeguards** (no facial recognition; only aggregate counts).  The result is faster detection of fraud or gaps, reduced manual audit load, and more credible reporting for the PMKVY/similar schemes.  

Key components include: on-site video inference (e.g. YOLO-based person and object detection with multi-object tracking), an alert-generation engine (rule-based comparison of detected counts vs. expected), and a web dashboard for scheme monitors.  The prototype targets >90% accuracy in counting, <1-second processing latency per frame, and operation on devices like NVIDIA Jetson or Google Coral (optimized via ONNX/TensorRT) to meet rural bandwidth limits.  An end-to-end demonstrator (simulated video of 3 centres) will show normal operation, attendance mismatch alerts, missing-equipment alerts, and offline-sync behavior.  A slide deck (8–12 slides) will illustrate the problem, solution architecture (with a mermaid flowchart), model choices (with performance comparisons), and implementation plan.  

**Outcomes:** A working pipeline on sample footage, a compliance dashboard highlighting exceptions, a privacy report, and measured accuracy results on test scenarios.  This approach – **“AI-empowered continuous compliance monitoring”** – transforms passive CCTV into an active oversight tool, aligning with MSDE’s Smart Education goals and enhancing PMKVY programme transparency.  

## Problem Definition and Objectives  
**Scope:**  Government-funded skill schemes (e.g. PMKVY) certify thousands of public/private training centres across India.  These centres submit data on trainee attendance and maintain approved infrastructure (machines, benches, seats).  However, **physical inspections are infrequent**; between visits, centres may misreport attendance or fail to maintain equipment.  The result is data leakage (over-reported beneficiaries, lost funds) and questionable programme credibility.

**Objectives:**  The problem statement calls for an AI solution that processes *live or periodic video* from centre cameras to **validate** the centre’s submissions in real time.  Specifically, the system must:
- **Estimate actual attendance** by counting people (trainees) present in the classroom/workshop, and compare against the official roster (expected count).  
- **Detect infrastructure compliance** by verifying that all **sanctioned equipment** (e.g. workbenches, machines, chairs) are present and apparently operational.  
- **Generate alerts** for any discrepancies (attendance shortfall, missing/broken equipment) immediately, rather than waiting for the next audit.  
- **Operate under constraints** of low-cost hardware, modest connectivity, and varied camera quality in rural/semi-urban centres.  
- **Preserve privacy**, using only aggregate presence (no face recognition) where possible.  

**Success Criteria:**  A solution succeeds if it can reliably flag real issues with minimal false alarms, requiring scheme auditors to investigate only true exceptions.  It should demonstrate (on demo data) high **accuracy** (e.g. >90% correct counts, low false-positive rate), **low latency** (near real-time), and **bandwidth efficiency** (sending only small metadata events).  The prototype must include a monitoring dashboard for scheme officials, a privacy design note, and quantified accuracy (false positive/negative rates) on test footage.  

## Primary Stakeholders and Needs  
- **MSDE / Scheme Monitors:** Need *trustworthy compliance data*. They want to detect fraud or maintenance lapses quickly, without deploying more human inspectors. A dashboard that highlights only non-compliant centres (instead of endless video) lets them focus audits effectively.
- **Training Centre Managers:** Need a fair system – any monitoring should respect trainee privacy and not unduly penalize centres for minor variances. They benefit if genuine centres with good attendance/infrastructure are validated, and only problematic cases get attention.
- **Trainees:** Their privacy should be protected. They should not be individually identified or tracked (compliance only requires headcount, not names).
- **Government and Taxpayers:** Want assurance that public funds (for training and equipment) are used properly. Automated monitoring should reduce leakage and improve the credibility of PMKVY reporting.
- **Regulators/Legal:** Require any surveillance to comply with data laws. The design must avoid biometric processing (to respect privacy rights) and should have clear policies on data retention and consent.  

In summary, stakeholders need an **automated, privacy-aware oversight tool** that sits on top of CCTV feeds and only exposes summary alerts and counts to humans.

## Functional Requirements  

- **People/Attendance Detection:** Continuously analyze video to **detect and count people** in the frame. Use a trained object detector (e.g. YOLO) to find persons, then apply multi-object tracking (ByteTrack/DeepSORT) to avoid double-counting. Aggregate presence over a time window (e.g. last 5–10 minutes) to smooth out brief occlusions.  
- **Equipment Detection:** Detect and count **approved equipment items** (workbenches, machines, chairs, etc.). This can use the same object-detector framework with custom classes. The system should verify each type against the centre’s approved inventory. For example, if 10 machines are sanctioned, the detector should confirm how many machines are visible.  
- **Operability Check (visual):** Optionally infer if equipment appears operational (e.g. powered on lights, non-obstructed), though full operability may require human follow-up. At minimum, flag absent or obviously broken items (e.g. open circuit, heavy dust).  
- **Rule Engine / Discrepancy Logic:** Compare **detected counts** vs **expected counts**. Configurable rules handle tolerances (e.g. allow 5% variation). Examples:  
  - If `|detected_people – expected_people| > threshold`, raise an attendance alert.  
  - If any approved item’s detected count is zero or below a fraction (e.g. <70% of expected), flag missing infrastructure.  
- **Alerting/Dashboard:** When a discrepancy is found, generate a structured alert record (JSON) with centre ID, timestamp, issue type, and metrics (e.g. expected vs actual). Alerts feed into a central monitoring dashboard (web UI) that lists flagged centres, deviation details, and severity. Example dashboard columns: Centre, % Attendance, Missing Items, Alert Level, Notes.  
- **Edge Processing and Low-Bandwidth Mode:** All heavy analysis (detection, counting) must run on-site (edge device) to avoid streaming raw video. Only compact results (counts, events) are transmitted. In low-connectivity situations, data should buffer locally and sync when network returns. The system must function with modest cameras (e.g. 480p–720p at 5–10fps).  
- **Privacy Safeguards:** The system **must not perform facial recognition or record personal ID**. It should explicitly use aggregate or silhouette-based presence. Options: blur faces on-device, do not store raw images, and ensure transmitted data contains no PII. A design note should document these measures.  
- **Evidence and Retention Policy:** Store only derived data: time-stamped counts and alert logs (not video frames). Define retention (e.g. keep logs 6 months). Ensure traceability (e.g. include a screenshot or cropped frame *only if necessary* to investigate an alert, with faces obscured).  

These requirements ensure the system **meets the PS objectives**: attendance checking, inventory monitoring, continuous operation, and privacy.

## Non-Functional Requirements  

- **Accuracy Targets:** Aim for **high detection accuracy** (e.g. >90% recall/precision) in people counting and object detection. False negatives (missed people or machines) should be minimized (<5%), to avoid missing genuine issues. False positives (spuriously flagging compliant centres) should also be low (<5%), to prevent unnecessary inspections. These targets will be assessed on the demo dataset (sample footage).  
- **Latency:** Processing should be near-real-time. Ideally, analysis lags video by ≤1 second. (Edge inference on each frame or batch should be ≤100ms if possible.) Dashboard alerts may update every minute.  
- **Bandwidth:** Because many centres have limited connectivity, the system should use **minimal bandwidth**. Instead of continuous video streaming (which can be >5–10Mbps if raw HD), it will send only small payloads (e.g. JSON alerts of a few KB). Even periodic snapshot images should be highly compressed or avoided. The design should target under ~100 Kbps sustained on average.  
- **Compute Footprint:** The solution must run on low-power hardware (total power <15–30W if possible). Examples: NVIDIA Jetson Nano (5–10W), Jetson Xavier NX (10–30W), or Google Coral (2–5W + Pi). These must fit a budget for large-scale deployment. Using **model quantization/optimization** (e.g. ONNX RT, TensorRT) is needed to hit real-time rates. If a centre has only a CPU, the model should degrade gracefully (lower FPS or resolution).  
- **Camera Quality Variations:** The solution should be robust to typical rural camera issues: low resolution (480p), low frame rate (5fps), poor lighting, and wide-angle distortion. It should tolerate fixed-angle indoor cameras with cluttered backgrounds. Pre- and post-processing (adaptive thresholding, frame selection) can help.  
- **Reliability/Robustness:** The system should handle temporary outages or poor data. For example, if the camera feed is lost or obstructed, it should log “no feed” rather than crash. It should recover from reboots (buffer until reconnection). In cases of persistent ambiguity (e.g. heavy occlusion), it can mark data uncertain rather than miscount.  
- **Privacy/Legal Compliance:** In India, there is growing focus on personal data protection (Supreme Court’s Puttaswamy judgment, draft DP law). The design must respect these principles: **data minimization** (store only event logs), **no unauthorized recording** (use only on authorized CCTV), **no face ID** (so it’s not “biometric”).  The “Privacy by Design” approach (aggregate counts only) avoids many legal issues. The dashboard must be secured (HTTPS, auth) to protect data.  
- **Scalability and Maintainability:** If proven, the solution could roll out to hundreds of centres. The architecture (e.g. API server, DB) should allow many simultaneous centres. Code should use containers (Docker) and open-source libraries for ease of maintenance.  

Together, these non-functional constraints will shape design choices: e.g. trade accuracy for speed (small YOLO model), minimize data transfer, and focus on reliable alerting rather than perfect counts.

## Proposed Architecture  

Below is a high-level system architecture.  Video is captured by existing CCTV and fed into an on-site edge device.  Edge-side AI models (person detector, equipment detector, multi-object tracker) analyze frames continuously, producing counts and events.  A lightweight **Edge Gateway** sends only structured alerts/metrics (not raw video) to a central server when a discrepancy is detected.  The central **Compliance Engine** then logs these in a database and the **Monitoring Dashboard** UI highlights flagged centres for human follow-up.

```mermaid
graph LR
    subgraph "Training Centre (Edge Module)"
        Camera[Camera Feed] -->|Frames| Capture(Frame Capture)
        Capture --> People[Person Detector]
        Capture --> Equipment[Equipment Detector]
        People --> TrackPeople(Person Tracker/Counter)
        Equipment --> TrackEquip(Equipment Tracker)
        TrackPeople --> EventGen(Event Generator)
        TrackEquip --> EventGen
        EventGen --> Net(Network Interface)
    end
    subgraph "Central Server (Scheme HQ)"
        Net --> Compliance(Compliance Engine)
        Compliance --> DB[(Database)]
        DB --> Dashboard[Monitoring Dashboard UI]
        Compliance --> Dashboard
    end
```

- **Edge Module:** A small PC/embedded board receives the camera stream. It runs two neural models: one for **person detection** and one for **equipment detection** (these could share a single multi-class model if desired). Detected objects are tracked over time to count unique individuals and items. The **Event Generator** aggregates counts in each batch and compares to expected values (pulling the centre’s approved inventory from local config). If a threshold is breached, it packages an alert.  
- **Network Interface:** Sends concise alerts (JSON packets, e.g. `{center: ID, time: T, type: "attendance", expected:30, actual:22}`) to the central API via HTTPS. If offline, buffers events in local storage.  
- **Central Server:** Receives alerts, records them in a database (for audit). Runs a **Compliance Engine** that may apply additional logic (e.g. escalate repeated alerts, correlate with time). The web-based **Dashboard** (React/Next.js app) queries this DB to show live centre status. It lists each centre’s recent attendance %, missing equipment, and flags severity (Green/Yellow/Red).  

This architecture ensures minimal data transfer (edge→cloud only sends alerts, not video), near-real-time response, and a clear separation between **edge analytics** and **central monitoring**.

## Recommended Models, Datasets and Evaluation  

**Models & Algorithms:**  
- **Object Detection:** Use a YOLO-family model for speed/accuracy tradeoff. For example, **YOLOv8-nano** is a lightweight variant suitable for edge inference. It detects “person” and custom classes (e.g. “machine”, “bench”, “seat”) with one pass. Alternative detectors: SSD-MobileNet or EfficientDet-lite for very low-power devices; *Faster R-CNN* if only GPU/server deployment (too slow for edge).  
- **Tracking:** Apply a real-time multi-object tracker like **ByteTrack** or **BoT-SORT** on YOLO’s outputs to assign persistent IDs frame-to-frame. This avoids double counting the same person in multiple frames. The tracker outputs an occupancy count over time.  
- **Edge Inference Optimization:** Export models to ONNX or TensorRT (as YOLO docs recommend) for accelerated edge performance. Quantization to INT8 (if hardware supports) can further speed up.  

**Datasets / Training:**  
- **People:** The COCO dataset includes “person” labels; pre-trained YOLO can detect people robustly. Fine-tuning on classroom images (if available) could adapt to typical angles and occlusions.  
- **Equipment:** Likely no public dataset of “machines” or “workbench”. We would collect a small dataset of representative images from sample footage or public workshops. Data augmentation (rotations, lighting) will improve robustness. If insufficient real images exist, one can synthesize or use transfer learning.  
- **Annotation:** Label at least a few hundred images for each object class. Alternatively use synthetic scenes or overlay machinery images on varied backgrounds. Ensure diversity in viewpoint and background clutter.  
- **Test / Demo Data:** Since sample centre footage is provided (per PS), use that for validation. Additionally, one can simulate variations: e.g., remove a machine from frame to test detection of missing equipment.  

**Evaluation Metrics & Scenarios:**  
- **Accuracy:** Compute **precision/recall (mAP)** for detection on a held-out set of annotated frames. Also measure **counting error**: mean absolute error of predicted count vs. ground truth per frame.  
- **False-Pos/Neg Rates:** Specifically measure the rate of *false alerts*: e.g. times when normal attendance is flagged (false positive) vs. genuine shortfalls missed (false negative). The PS requires reporting “false-positive/false-negative assessment” on the demo data. Aim for FPR <5%.  
- **Scenarios to Test:**  
  1. *Normal Attendance:* Detected ≈ Expected (Green signal).  
  2. *Low Attendance:* e.g. expected=30, actual≈18 (Yellow/Red alert).  
  3. *Missing Equipment:* e.g. one machine or 5 seats missing (infrastructure alert).  
  4. *Varying Lighting/Angle:* Check robustness (e.g. morning vs. afternoon light).  
  5. *Connectivity Loss:* Edge collects events locally, syncs later (test buffering).  
- **Benchmarking:** Reference [33] shows Jetson devices achieving >20–30 FPS for YOLOv8 on small models, which is sufficient for sub-second processing. We will log inference time and bandwidth usage as part of evaluation.  

By choosing proven architectures (YOLO+ByteTrack) and measuring on realistic footage, we ensure the system meets the functional accuracy and performance requirements.

## Low-Bandwidth Deployment & Privacy Techniques  

**Edge Deployment for Low Bandwidth:**  Instead of streaming video, each training centre will run the analytics *on-site*. Only summary events (counts, discrepancy flags) travel over the network. For example, a JSON event might be just 100 bytes, compared to megabytes for video. If continuous connectivity is not assured, events are locally buffered and sent when online (e.g. using a persistent message queue or local DB). Additionally, the edge system can send occasional aggregated reports (e.g. hourly attendance graphs) that are very lightweight. If a centre’s internet is extremely limited, the system could fall back to analyzing intermittently (e.g. once an hour) rather than continuous, still catching persistent issues.

**Privacy-Preserving Techniques:**  The design avoids any identification of individuals:  
- **Aggregate Counts Only:** The AI simply recognizes “person present” without extracting identity. There is no facial recognition or tracking beyond one session. A training centre staff list is not matched to video.  
- **On-Device Processing:** Video never leaves the centre except in extremely anonymized form. No raw footage is uploaded or stored centrally. This follows the principle “processed on the premises” to minimize data exposure.  
- **Data Minimization:** Only non-sensitive metadata is retained (timestamped counts, alert codes). For instance, an alert might say “Centre A, 10:15am – 12 of 30 trainees detected, 18 missing” without any image.  
- **Optional Blurring/Obfuscation:** As an extra layer, the edge software could blur faces on any saved frames (if snapshots are needed for audit). But by default, no images are kept at all.  
- **Legal Compliance:** Under GDPR-like thinking (and proposed Indian privacy laws), our system would likely be considered “non-biometric processing” because it does not establish identity. One vendor summary notes that camera-based people counting “captures faces” and triggers GDPR assessments, whereas privacy-first systems capture “no personal data”. By never storing video or IDs, we aim to sidestep heavy regulatory constraints. Data encryption in transit and access controls on the dashboard complete the security picture.  

In sum, the deployment emphasizes **local inference + sending only flags**, aligning with the PS directive of “privacy-preserving design” and ensuring compliance with Indian privacy principles.

## Minimum-Viable Product (MVP) & Slide Deck Plan  

The **MVP** for a hackathon demo should illustrate the full pipeline on sample data. We propose simulating **3 training centres** (each with its own video feed and parameters). We will create **4 test scenarios** to showcase functionality:

- **Scenario 1: Normal Operation (Green).** Centre A has expected 25 trainees and all equipment present. The system’s dashboard shows ~100% attendance, no missing items (no alert).  
- **Scenario 2: Attendance Mismatch (Yellow/Red).** Centre B expects 30 trainees, but only ~20 are detected consistently. The dashboard highlights “Attendance 67% (20/30)” and an alert row to “Inspect”.  
- **Scenario 3: Missing Equipment (Yellow/Red).** Centre C has 6 sanctioned machines, but one is absent or broken. The system detects only 5, and flags “1 machine missing – check infra.”  
- **Scenario 4: Offline Sync.** Centre B (or A) goes into simulated no-internet mode for 30 minutes. During that time it still logs events locally. When connectivity resumes, the queued alerts are sent and appear on the dashboard, demonstrating the resilience.  

**Dashboard:** A mock UI (can be static or lightly functional) will list centres A, B, C and columns for “Attendance %”, “Missing Items”, and “Status”. Red/Yellow highlights draw attention to problems. Example: 

| Centre | Attendance | Missing Infra | Status  | Action        |
|--------|-----------:|---------------|---------|---------------|
| A      | 96% (24/25) | –             | Green   | –             |
| B      | **67% (20/30)** | –             | **High**  | **Inspect**     |
| C      | 92% (23/25) | 1 machine     | **Medium**| **Verify**      |

**Slide Deck (8–12 slides):**  The presentation will follow the typical SIH format:

1. **Title Slide:** “AI-based Monitoring of Training Centres” with team info.  
   *Visuals:* MSDE/skill logo, background image of a classroom or CCTV icon. Speaker note: brief intro.  
2. **Problem Statement:** Outline the inspection gap and compliance risks (attendance fraud, missing equipment).  
   *Bullets:* “Periodic audits miss interim issues… Passive CCTV records but unused… Impact on transparency.”  
   *Visual:* Diagram of inspection timeline / CCTV image.  
3. **Solution Overview:** “Edge AI for Compliance.” Introduce the concept of on-site analytics and dashboard alerts.  
   *Bullets:* “Real-time attendance & infra checks; Alert on discrepancy; Privacy by design.”  
   *Visual:* High-level flowchart (simplified version of architecture).  
4. **Architecture Diagram:** The mermaid pipeline (above) with a walk-through of components (Edge AI, Compliance engine, Dashboard).  
   *Visual:* Mermaid flowchart (as above).  
5. **Functional Requirements:** List core functions: person count, equipment count, rule engine, alerts.  
   *Bullets:* “Object detection + tracking for attendance; Inventory recognition; Discrepancy rules; Privacy constraints.”  
6. **Models & Data:** Summarize chosen algorithms: YOLOv8 (or NAS-YOLO) for detection, ByteTrack for tracking, etc.  
   *Bullet:* table or list comparing candidate models (speed vs accuracy).  
   *Table Visual:*  
   | Model          | Speed    | Accuracy   | Edge Support   | Notes                     |
   |----------------|:--------:|:----------:|:--------------:|---------------------------|
   | YOLOv8-nano    | ~20–30fps (GPU) | High (0.45 mAP) | Yes (Jetson/TPU) | Best real-time detector |
   | SSD-MobileNet  | >30fps (CPU) | Medium    | Yes (CPU/TPU)   | Very lightweight, moderate mAP |
   | Faster R-CNN   | ~5fps (GPU)  | Very High | No (too heavy)  | Overkill for edge, slow   |
   *(Speaker notes:* cite [33] for YOLO speeds on Jetson.*)  
7. **Low-Bandwidth & Privacy:** Explain edge processing, event-only data flow, no FR.  
   *Bullets:* “Edge inference → JSON alerts only; Buffer if offline; No PII, GDPR/EU-AI safe mode.”  
   *Visual:* Icon of on-device processing or network vs. local.  
8. **Demo Scenarios:** Outline the 4 scenarios above (normal vs alerts) with screenshots/sketches of expected outputs.  
   *Bullet:* “Show centre feeds + final dashboard states for each scenario.”  
9. **Tech Stack & MVP Scope:** List technologies and deliverables:  
   - Edge: Python, OpenCV, YOLO/ONNX.  
   - Cloud: FastAPI, PostgreSQL, React dashboard.  
   - DevOps: Docker, possible Jetson or Coral.  
   - *Deliverables:* Prototype pipeline on sample video, source code, PPT, accuracy report.  
10. **Timeline & Team:** Gantt or bullet plan (Day1: model, Day2: pipeline, Day3: UI, Day4: testing, Day5: finalize).  
    *Visual:* Simple timeline (mermaid Gantt or graphic).  
    *Roles:* ML engineer, backend dev, frontend dev (3–4 members).  
11. **Risks & Ethics:** List limitations and mitigations: e.g. occlusion may undercount (mitigate with time-averaging), false alerts (tune thresholds), legal (inform trainees of CCTV use).  
    *Bullets:* “Detection errors; Hardware failure; Privacy sensitivities – ensure consent and transparency.”  
12. **Conclusion / References:** Summarize impact (“proactive compliance monitoring, not reactive auditing”) and note key references (PS details, YOLO docs).  

Each slide will have concise bullets (3–5 per slide) and speaker notes elaborating points. *Visual assets:* recommended images include a CCTV camera icon/classroom, sample dashboard screenshot, architecture diagram (mermaid), and possibly a photo of an industrial training workshop to illustrate equipment checks. 

## Implementation Timeline and Resources  

A typical hackathon timeline (~5 working days) might be:

```mermaid
gantt
    title Project Timeline
    dateFormat  YYYY-MM-DD
    section Day 1
      Data Collection & Planning   :done, 2026-10-04, 1d
      Select Models / Prototypes   :done, 2026-10-04, 1d
    section Day 2
      Train/Optimize AI Models     :active, 2026-10-05, 1d
      Edge Setup & Inference Code  :active, 2026-10-05, 1d
    section Day 3
      Backend & API Development    :2026-10-06, 1d
      Dashboard UI Implementation  :2026-10-06, 1d
    section Day 4
      Integration & Testing        :2026-10-07, 1d
      Demo Data Preparation        :2026-10-07, 1d
    section Day 5
      Optimization & Documentation :2026-10-08, 1d
      Presentation Preparation     :2026-10-08, 1d
```

**Team Roles (3–4 members):**  
- *Computer Vision Engineer:* Collect/train detection models (YOLO), build tracking.  
- *Software Developer (Edge):* Integrate inference code on device (Python+OpenCV/ONNX), implement discrepancy logic.  
- *Backend Developer:* Set up server (FastAPI), database (PostgreSQL) for alerts.  
- *Frontend/UI Developer:* Create the dashboard (React or simple Flask UI) and visuals.  
- *DevOps/QA (optional 4th role):* Containerize components (Docker), handle deployment scripts, test scenarios.  

**Tech Stack:** Python (PyTorch/Ultralytics, OpenCV), ONNX/TensorRT for edge speed, FastAPI/Flask for backend, React.js or HTML/CSS for dashboard, PostgreSQL or SQLite for data store, Docker to package. Hardware ideally includes one GPU-enabled laptop for training and a Jetson/Coral dev kit for testing edge inference. 

**Resource Estimate:**  This is a modest project scale. Assuming pre-trained models and sample video, 3–4 developers should complete a functional prototype in 5 days. Key resources: GPU workstation (for initial model work), one or two edge devices (Pi/Jetson), webcams or sample video files. Open-source libraries should cover most needs.  

## Risks, Limitations and Ethical/Legal Notes  

- **Detection Errors:** Crowded scenes, occlusions, or poor lighting can cause undercounting. We mitigate by *temporal aggregation* (multiple frames) and conservative alerts (e.g. trigger only if consistent shortfall). *False negatives* (missing a problem) risk leakage; *false positives* (spurious alerts) waste auditors’ time. We will tune thresholds on the demo data to balance this and report the error rates.  
- **Infrastructure Visibility:** Cameras might not cover all areas (e.g. rear workshop). Our solution assumes key zones are in view. Unseen infra (outside camera) cannot be monitored – a limitation of any camera-based approach. We’ll note that a centre could game the system by hiding issues off-camera.  
- **Privacy Concerns:** Even aggregate camera monitoring can raise privacy flags. We must ensure trainees consent to routine CCTV (typically standard in institutes) and that no facial data is stored. A clear policy (and possibly signage) should communicate that only aggregate counts are used. The solution is deliberately designed to avoid “surveillance creep” by not identifying individuals.  
- **Legal Compliance:** Although India lacks a specific CCTV law, processing by AI may fall under upcoming Data Protection laws. By not using biometric identification (faces), we likely avoid “sensitive personal data” classification. We will follow MSDE guidelines for data retention and ensure any scraped images (for evidence) are promptly deleted.  
- **Robustness:** Edge hardware could fail or need updates. The system should self-recover and log errors. Provide fallback (e.g. email alert of “system offline”). Plan for easy re-deployment (Docker images) so centres can update software securely.  
- **Scope Limitations:** The AI can only see *visible* trainees and equipment. It cannot verify functional use of equipment or whether a trainee is attentive. Non-visual compliance (e.g. syllabus coverage) is out of scope. This system supplements but does not replace human audits.  

In conclusion, while technical and social challenges exist, the design emphasizes transparency, minimal personal data use, and clear audit trails. By proactively surfacing only concrete discrepancies, it aligns with ethical best practices (e.g. privacy-by-design) while addressing the PS’s integrity concerns.  

**Sources:** Problem context from the PS description; MSDE’s SIDH dashboard report; YOLO/docs and benchmarks; privacy analysis from Ariadne Maps. Additional references include Ultralytics YOLO docs (for model details) and NVIDIA’s Jetson benchmarks. 

---

## PPT Slide Content Outline  

Below is a slide-by-slide content plan. Each slide lists **Title**, bullet points for on-screen text, speaker notes, and suggested visuals/assets.

1. **Title Slide**  
   - **Title:** *AI-Based Real-Time Monitoring of Training Centres*  
   - **Sub-title:** Attendance & Infrastructure Compliance  
   - **Team:** (Names, Institution)  
   - **Bullet Points (if any):** Programme: Smart India Hackathon 2026; MSDE Ministry.  
   - **Speaker Notes:** Briefly introduce the team and the project theme (Smart Education – CCTV analytics). Emphasize the goal: converting CCTV feeds into compliance alerts.  
   - **Visual:** Background image of a classroom or CCTV camera icon; MSDE/PMKVY logo (if available).  

2. **Problem & Challenges**  
   - **Title:** *Compliance Gaps in Skill Training*  
   - **Bullet Points:**  
     - Periodic audits miss interim issues (attendance fraud, missing equipment).  
     - Large network of centres (public/private) with inconsistent record-keeping.  
     - Passive CCTV records are under-used.  
     - Manual inspection is slow/expensive.  
   - **Speaker Notes:** Explain the two core issues from the PS: attendance vs. reported, and infrastructure maintenance. Cite real stats or quotes (e.g. MSDE notes 22L dropouts to highlight scale). Stress that human patrols can’t scale.  
   - **Visual:** A timeline graphic (inspections vs. interim gap) or split photo (left: official report form, right: empty classroom).  

3. **Proposed Solution**  
   - **Title:** *Edge AI for Continuous Compliance*  
   - **Bullet Points:**  
     - On-site video analytics to **count trainees** and **detect equipment**.  
     - Compare real-time counts to official records.  
     - Flag only genuine discrepancies (attendance shortfall, missing machines).  
     - Privacy by design: aggregate presence, **no facial ID**.  
   - **Speaker Notes:** Summarize how CCTV + AI = active monitoring. Emphasize near-real-time alerts vs. waiting for audits. Mention that solution suits rural constraints (low bandwidth mode).  
   - **Visual:** Simplified pipeline icon (camera → computer → alert icon). Could use an infographic showing “CCTV camera + brain (AI) -> alert”.  

4. **System Architecture**  
   - **Title:** *System Architecture*  
   - **Bullet Points:**  
     - **Edge Module:** Person & object detectors + tracker on local device.  
     - **Event Generation:** Counts vs. expected -> flag anomalies.  
     - **Central Server:** Stores events, runs compliance logic, powers dashboard.  
   - **Speaker Notes:** Walk through the mermaid diagram (below slide as figure): camera → edge → cloud → dashboard. Explain each block. Note the minimal data flow: “Only alerts leave the site.”  
   - **Visual:** *Embed the mermaid diagram* (as shown earlier). Ensure it’s legible. Possibly show arrows and labels “Edge Device”, “Compliance Engine”, “Dashboard”.  

5. **Functional Requirements**  
   - **Title:** *Key Functionalities*  
   - **Bullet Points:**  
     - **Attendance Estimation:** Detect and count people in video (using YOLO + tracker).  
     - **Equipment Detection:** Recognize approved items (machines, benches, seats).  
     - **Rules Engine:** Compare detected vs expected counts; handle tolerances.  
     - **Alerts & Dashboard:** Generate concise alerts for scheme monitors.  
     - **Privacy Controls:** Work only with counts (no face recognition).  
   - **Speaker Notes:** Elaborate how each function maps to the PS bullet points. E.g. “attendance estimation” uses person detection to verify on-roll vs actual. Stress “flag, don’t watch video” as PS wants.  
   - **Visual:** Perhaps an icon for each bullet: person icon, wrench/machine icon, exclamation mark, dashboard chart, privacy shield.  

6. **Models & Data**  
   - **Title:** *AI Models and Data Approach*  
   - **Bullet Points:**  
     - **YOLOv8 (Ultralytics)** for real-time object detection.  
     - **Tracker:** ByteTrack/DeepSORT for stable person counting.  
     - **Dataset:** COCO (person) + custom images for machines/workbenches. Data augmentation.  
     - **Training:** Transfer learning on small labelled set; export to ONNX/TensorRT for edge.  
   - **Speaker Notes:** Justify choices: YOLO is proven for speed and edge use. Mention possible alternatives (MobileNet-SSD if needed) and why they were not chosen. Outline plan for collecting any missing training data.  
   - **Visual:** A small table comparing detectors: e.g.:  

     | Model         | Speed       | Accuracy   | Edge Suitability    |
     |--------------|:-----------:|:----------:|:-------------------:|
     | YOLOv8 Nano  | ~20–30 FPS | High (mAP~0.45) | Excellent (GPU/TPU) |
     | SSD-MobileNet| >30 FPS (CPU) | Medium    | Good (CPU only)      |
     | Faster RCNN  | ~5 FPS      | Very High  | Poor (slow)         |
   
   *(Callout: We target ~20 FPS on-device for real-time processing.)*  

7. **Low-Bandwidth & Privacy**  
   - **Title:** *Edge Processing & Privacy*  
   - **Bullet Points:**  
     - All inference runs *locally*; **no raw video uploaded**.  
     - Only send small JSON alerts (<<100 bytes) over network.  
     - Supports **offline mode**: buffer & sync later.  
     - **Privacy by Design:** Only aggregate counts; no face or personal ID.  
     - Complies with Indian data norms (camera used by permission, data-minimization).  
   - **Speaker Notes:** Emphasize how this meets PS requirements for rural bandwidth and trainee privacy. Cite Ariadne’s point that camera systems capture biometric data requiring GDPR risk assessments, whereas our count-only approach avoids that.  
   - **Visual:** Graphic showing “Edge device with padlock” or “data stream: [camera] -> [edge] (counts only)”. Possibly an icon of a shield or blurred faces.  

8. **Demo Scenarios & Dashboard**  
   - **Title:** *MVP Demo Scenarios*  
   - **Bullet Points:**  
     - **Scenario 1 (Normal):** Attendance ~Expected (dashboard shows GREEN).  
     - **Scenario 2 (Attendance alert):** Expected 30, detected ~20 (dashboard flags RED).  
     - **Scenario 3 (Infra alert):** Missing 1/6 machines (flag Yellow).  
     - **Scenario 4 (Offline sync):** Edge offline for 30min, events buffered, then synchronized.  
   - **Speaker Notes:** Describe each scenario’s setup and expected system behavior. Explain what the dashboard will display (e.g. highlight centre B in red in scenario 2). Mention accuracy results (e.g. “we expect <5% count error”).  
   - **Visual:** Mock-up of the dashboard (table row examples). Possibly side-by-side images of one camera frame and the resulting alert row.  

9. **Implementation Plan & Timeline**  
   - **Title:** *Project Plan & Team*  
   - **Bullet Points:**  
     - Day 1: Data gathering, model selection, initial training.  
     - Day 2: Edge inference pipeline (detection+tracking) coded.  
     - Day 3: Backend API + database; start dashboard UI.  
     - Day 4: Integration, testing on demo videos.  
     - Day 5: Tuning, documentation, final presentation prep.  
     - **Team (3–4):** CV engineer, backend developer, frontend UI, DevOps/tester.  
     - **Tech Stack:** Python, OpenCV, YOLO (Ultralytics), ONNX/TensorRT, FastAPI, React/Next.js, Docker.  
   - **Speaker Notes:** Walk through the schedule. Emphasize parallel workstreams (edge vs. server). Mention any tools (e.g. using NVIDIA Jetson for on-device tests).  
   - **Visual:** *Embed mermaid Gantt chart* (as above), or a simple timeline graphic.  

10. **Risks & Ethical Considerations**  
    - **Title:** *Risks, Limitations & Ethics*  
    - **Bullet Points:**  
      - **Model Limitations:** Occlusion/lighting may reduce count accuracy. Mitigate with longer observation windows.  
      - **False Alarms:** Could burden inspectors; we’ll tune to avoid over-triggering.  
      - **Privacy:** No identity stored; still require transparency (inform trainees CCTV+AI use).  
      - **Maintenance:** Hardware failures or network outages must be handled.  
      - **Ethics:** Ensure camera consent, use results responsibly (alerts reviewed, not automatic punishment).  
    - **Speaker Notes:** Acknowledge imperfections (no AI is perfect). Highlight that policy oversight is needed: e.g. a flagged centre should have a chance to explain anomalies. Emphasize that this tool is to **assist**, not replace human judgement.  
    - **Visual:** Iconic “warning triangle” with text like “Accuracy / Privacy / Bias” or a bulleted list graphic.  

11. **Conclusion / Impact**  
    - **Title:** *Expected Impact & Next Steps*  
    - **Bullet Points:**  
      - Enable **real-time oversight**, drastically reducing undetected non-compliance.  
      - Increase trust in reported training outcomes and efficient audit targeting.  
      - Scalable to all government schemes with existing CCTV.  
      - Next: pilot in a few centres, gather real data for refinement.  
    - **Speaker Notes:** Summarize how this meets the PS goals (leakage reduction, credible data). Mention potential expansions (analytics on attendance trends, anomaly graphs). End on a note of confidence in the approach and readiness to demo.  
    - **Visual:** Graphical summary (e.g. “Before vs After AI-monitoring”), or a simple impact chart (less leakage).  

12. **References & Q&A** (optional)  
    - **Title:** *References*  
    - **Bullet Points:** (No speaker text, just sources like:)  
      - PS 26245 description (MSDE Smart India Hackathon)  
      - YOLO and Tracking (Ultralytics docs)  
      - NVIDIA Jetson performance  
      - Government reports (SIDH dashboard, LSQ answers)  
      - Privacy considerations (Ariadne Maps)  
    - **Speaker Notes:** Cite the above sources if any claims are questioned. Offer to share links if needed.  
    - **Visual:** Logos of references (e.g. Ultralytics, MSDE), if space allows.  

Each slide’s **visuals** should reinforce the text: e.g. flowcharts, sample images of a classroom/workshop (for context), screenshots of detection, and the dashboard mockup. Any images of people should respect privacy (e.g. back-of-head or blurred).  All text should be concise; the speaker will elaborate on each bullet. 

This completes the slide plan and content mapping to the SIH evaluation criteria: it covers technical innovation, implementation feasibility, dataset use, evaluation metrics, deployment strategy, and project management.