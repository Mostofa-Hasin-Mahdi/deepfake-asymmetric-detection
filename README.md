# Real-Time Video Manipulation Detection and Stream Interception via Asymmetric Resource Allocation on Resource-Constrained Hardware

An end-to-end research prototype and systems architecture designed to detect real-time synthetic media (deepfakes) on low-tier, resource-constrained mobile devices.

By separating the local operating system interception pipeline from heavy neural verification, this system utilizes an **asymmetric split-inference gating mechanism**. The local client remains in a near-zero resource state until a lightweight structural tripwire detects temporal/spatial anomalies in active screen streams, offloading targeted validation tasks to a remote GPU server.

---

## 🏛️ System Architecture

The framework consists of three operational layers designed to operate strictly within tight hardware bounds (<= 2GB RAM, low-capacity battery profile):

```
       [ Android OS Stream ]
                 │ (MediaProjection / Accessibility API)
                 ▼
 ┌───────────────────────────────┐
 │       1. Local Client         │
 │  - Circular FIFO Memory Queue │
 │  - Grayscale Resizing (128x128)│
 │  - Facial Landmark Extraction │
 └───────────────┬───────────────┘
                 │
                 ▼
 ┌───────────────────────────────┐
 │   2. Conditional Failover Gate│  <-- Anomaly Score < Threshold? 
 └───────────────┬───────────────┘      [Drop & Resume Sleeping State]
                 │ (Score >= Threshold)
                 ▼
 ┌───────────────────────────────┐
 │   3. Remote Cloud Backend     │
 │  - FastAPI Asynchronous Core  │
 │  - PyTorch Spatial-Temporal   │
 │    3D-CNN / MobileNet-LSTM    │
 └───────────────┬───────────────┘
                 │
                 ▼
      [ Actionable OS Alert ]

```

1. **Stream Interception Engine (Client):** Intercepts live video streams outside application sandboxes using Android's native `MediaProjection` and `AccessibilityService` virtual display buffers.
2. **Local Tripwire & Memory Protection:** Downsamples frames to 128x128 grayscale matrices and extracts 2D lip/facial coordinates. Data is stored in a fixed, non-allocating circular FIFO queue to eliminate Android garbage collection overhead.
3. **Asymmetric Failover Gate:** Calculates a low-overhead local variance score. If spatial/temporal desynchronization exceeds a configured threshold, a compressed Region of Interest (ROI) patch is packaged and offloaded asynchronously to the remote backend.
4. **Remote Verification Backend:** A high-throughput FastAPI/PyTorch server running lightweight MobileNet-LSTM or 3D-CNN models that performs split-second inference without writing data to disk.

---

## 🛠️ Tech Stack & Dependencies

* **Client / Mobile Interceptor:** Android SDK (Java/C++ via JNI), OpenCV Mobile, Google MediaPipe (Landmark Tracking), OkHttp3.
* **Server / ML Inference Core:** Python 3.10+, PyTorch, FastAPI, Uvicorn, ONNX Runtime, NumPy, OpenCV-Python.
* **Testing & Deployment Hardware:** Android device with 2GB RAM (API 29+), Server PC with an NVIDIA GPU (4GB+ VRAM).

---

## 🚀 Getting Started

### Prerequisites

* **Android Studio Ladybug** (or newer) with NDK configured.
* **Python 3.10+** and **CUDA-enabled PyTorch** on your server machine.
* **ADB (Android Debug Bridge)** enabled on your mobile testing device.

### 1. Server Setup (Verification Backend)

Clone the repository and install the backend environment:

```bash
git clone https://github.com/your-username/your-repo.name.git
cd your-repo.name/server

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

```

Start the asynchronous inference backend on your local network:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload

```

### 2. Client Setup (Android Edge Interceptor)

1. Open the `client/` directory in Android Studio.
2. Update the network endpoint in `app/src/main/res/values/config.xml` with your server PC's local IP address:
```xml
<string name="server_endpoint">http://192.168.1.X:8000/verify</string>

```


3. Build and deploy the APK to your test device via USB debugging.
4. Launch the app and grant the required **Screen Capture (MediaProjection)** and **Accessibility Service** permissions when prompted.

---

## 📊 Datasets & Model Training

This repository includes pre-processing scripts to convert heavy video datasets into compressed mathematical coordinate arrays for training:

* **FaceForensics++ (C23 Compression):** Used for baseline spatial forgery extraction.
* **Celeb-DF v2:** Used for evaluating fine-grained temporal lip-sync discrepancies.

To run the pre-processing pipeline and extract 128x128 grayscale facial crops:

```bash
python scripts/preprocess_videos.py --input_dir /path/to/raw_videos --output_dir ./data/processed_crops --target_size 128

```

To train the asymmetric classification model:

```bash
python scripts/train_model.py --data_dir ./data/processed_crops --epochs 30 --batch_size 64 --lr 0.001

```

---

## 🔬 Benchmark Results & Metrics

| Metric | Full Cloud Streaming | Full On-Device Inference | **Asymmetric Architecture (Ours)** |
| --- | --- | --- | --- |
| **Active RAM Footprint** | ~180 MB | ~450 MB | **< 85 MB** |
| **CPU Utilization** | ~12% | ~68% | **< 6% (Dormant State)** |
| **Network Data Transferred** | ~12.5 MB/min | 0 MB/min | **< 450 KB/burst** |
| **Detection Accuracy (AUC)** | 94.2% | 81.5% | **93.8%** |

---

## 📜 System Limitations

* **Display Sleep States:** When the physical display enters a locked or sleep state (`Display.STATE_OFF`), the operating system suspends the virtual display buffer, pausing pixel extraction.
* **Elevated Permission Requirements:** Background interception outside third-party sandboxes requires explicit system permissions (Accessibility Services or Shizuku/ADB debugging tokens).

---

## 📚 Citation

If you use this code or find our work useful in your research, please cite our thesis:

```bibtex
@mastersthesis{hasin2026realtime,
  author    = {Mostofa Hasin Mahd and Talal Sharar Apurbo and Md. Rajaul Morshad Saikot},
  title     = {Real-Time Video Manipulation Detection and Stream Interception via Asymmetric Resource Allocation on Resource-Constrained Hardware},
  school    = {Shanto Mariam University of Creative Technology},
  year      = {2026},
  type      = {Bachelor's Thesis}
}

```

---

## ⚖️ License

Distributed under the MIT License. See [`LICENSE`](https://www.google.com/search?q=LICENSE) for more information.