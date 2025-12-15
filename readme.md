README.md
# People Camera Detector (YOLO + OpenCV, macOS)

A lightweight Python project for real-time **person detection** using a laptop camera.  
Built with **Ultralytics YOLO** and **OpenCV**, optimized for **macOS (AVFoundation backend)**.

---

## 🚀 Features

- Real-time human detection from the laptop camera  
- YOLOv8 model (`yolov8n.pt` by default)  
- Bounding boxes + confidence scores  
- Person counter on screen  
- Optimized for macOS camera backend  
- Clean modular structure (`detector/` package)

---

## 📂 Project Structure

people_cam_detector/
│
├── main.py
├── requirements.txt
│
└── detector/
├── init.py
└── yolo_detector.py

---

## 🔧 Installation

### 1. Clone the project (or create folder)

```bash
git clone <your-repo-url>
cd people_cam_detector
2. Create virtual environment
python3 -m venv venv
source venv/bin/activate   # macOS/Linux
# Windows: venv\Scripts\activate
3. Install dependencies
pip install -r requirements.txt
Or manually:
pip install ultralytics opencv-python
macOS Camera Permissions
macOS may block Python from using the camera.
If camera doesn’t open:
Go to
System Settings → Privacy & Security → Camera
Allow access for:
Python
Terminal / iTerm / VS Code
If Python does not appear in the list, run:
python3 main.py
macOS should show a permission prompt.
To reset camera permissions:
sudo tccutil reset Camera
▶ Run the Detector
python3 main.py
Press Q to exit.
 How It Works
main.py opens camera using cv2.CAP_AVFOUNDATION (required on macOS)
Each frame is sent to YOLO for inference
Only detections with class person (ID 0) are shown
Bounding boxes and confidence values are drawn on the frame
Person count is displayed in real time
🗂 Dependencies
ultralytics
opencv-python

#Terminal command to start
source venv/bin/activate
python3 main.py# PeopleCamDetector
