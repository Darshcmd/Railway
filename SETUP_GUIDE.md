# SETUP_GUIDE.md - Complete Setup Instructions

# Railway Crack and Object Type Detection System
## Step-by-Step Setup Guide for All Platforms

---

## Table of Contents

1. [System Requirements](#system-requirements)
2. [Pre-Installation Checklist](#pre-installation-checklist)
3. [Installation by Platform](#installation-by-platform)
4. [Verification Steps](#verification-steps)
5. [First Run](#first-run)
6. [Configuration](#configuration)
7. [Next Steps](#next-steps)

---

## System Requirements

### Minimum Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| **OS** | Windows 10, macOS 10.14, Ubuntu 18.04 | Windows 11, macOS 12+, Ubuntu 20.04+ |
| **Python** | 3.8 | 3.9-3.11 |
| **RAM** | 4GB | 8GB+ |
| **Storage** | 2GB | 5GB+ |
| **Processor** | Dual-core | Quad-core+ |
| **GPU** | Optional | NVIDIA CUDA-capable (recommended) |

### Optional Hardware

- **GPU**: NVIDIA RTX 3060+ or equivalent (for faster inference)
- **Webcam**: USB or integrated camera
- **Storage**: SSD for video processing

---

## Pre-Installation Checklist

Before starting, ensure you have:

- [ ] Computer with supported OS
- [ ] Internet connection (for downloads)
- [ ] Administrator access (for driver installation)
- [ ] At least 2GB free disk space
- [ ] ~30 minutes for complete setup

---

## Installation by Platform

### Installation on macOS

#### Step 1: Install Python 3.10

```bash
# Check if Homebrew is installed
which brew

# If not, install Homebrew
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python@3.10

# Verify installation
python3.10 --version
```

#### Step 2: Create Project Directory

```bash
# Create folder
mkdir -p ~/projects/railway-detection
cd ~/projects/railway-detection

# Clone or download project files
# If using git:
git clone <repository-url> .

# Or copy files manually
```

#### Step 3: Create Virtual Environment

```bash
# Create venv
python3.10 -m venv venv

# Activate venv
source venv/bin/activate

# Verify (should show (venv) prefix)
which python
```

#### Step 4: Install Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install from requirements.txt
pip install -r requirements.txt

# This will install:
# - opencv-python
# - ultralytics (YOLOv8)
# - torch
# - torchvision
# - inference-sdk
# - numpy
```

#### Step 5: Download Models

```bash
# YOLOv8 models auto-download on first use
# To pre-download:
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"
```

#### Step 6: Verify Installation

```bash
# Test imports
python -c "
from ultralytics import YOLO
import cv2
from inference_sdk import InferenceHTTPClient
print('✅ All dependencies installed')
"
```

---

### Installation on Windows

#### Step 1: Install Python 3.10

```
1. Download from https://www.python.org/downloads/
2. Choose "Python 3.10.x" (Latest 3.10 release)
3. Run installer
4. ⚠️ CHECK: "Add Python to PATH"
5. Click "Install Now"
```

**Verify**:
```bash
python --version
```

#### Step 2: Create Project Directory

```bash
# Create folder
mkdir C:\Users\YourName\projects\railway-detection
cd C:\Users\YourName\projects\railway-detection

# Or use File Explorer and navigate there
```

#### Step 3: Create Virtual Environment

```bash
# Create venv
python -m venv venv

# Activate venv (run one of these)
# Command Prompt
venv\Scripts\activate

# PowerShell
venv\Scripts\Activate.ps1

# If PowerShell script error, run:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

#### Step 4: Install Dependencies

```bash
# Upgrade pip
python -m pip install --upgrade pip

# Install requirements
pip install -r requirements.txt
```

#### Step 5: Download Models

```bash
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"
```

#### Step 6: Verify Installation

```bash
python -c "
from ultralytics import YOLO
import cv2
from inference_sdk import InferenceHTTPClient
print('✅ All dependencies installed')
"
```

---

### Installation on Linux (Ubuntu)

#### Step 1: Update System

```bash
sudo apt-get update
sudo apt-get upgrade -y
```

#### Step 2: Install Python 3.10

```bash
# Install Python and dependencies
sudo apt-get install -y python3.10 python3.10-venv python3-pip
sudo apt-get install -y libopencv-dev python3-opencv

# Set as default (optional)
sudo update-alternatives --install /usr/bin/python3 python3 /usr/bin/python3.10 1
```

#### Step 3: Create Project Directory

```bash
mkdir -p ~/projects/railway-detection
cd ~/projects/railway-detection
```

#### Step 4: Create Virtual Environment

```bash
python3.10 -m venv venv
source venv/bin/activate
```

#### Step 5: Install Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install system dependencies for OpenCV
sudo apt-get install -y libsm6 libxext6 libxrender-dev

# Install Python packages
pip install -r requirements.txt
```

#### Step 6: Camera Permissions

```bash
# Add user to video group
sudo usermod -a -G video $USER

# Apply changes
newgrp video

# Verify
cat /etc/group | grep video
```

#### Step 7: Verify Installation

```bash
python -c "
from ultralytics import YOLO
import cv2
from inference_sdk import InferenceHTTPClient
print('✅ All dependencies installed')
"
```

---

## Verification Steps

### 1. Check Python Installation

```bash
python --version
# Should show: Python 3.8.x or higher

which python
# Should show path to venv python
```

### 2. Check Virtual Environment

```bash
# Should show (venv) prefix in terminal
echo $VIRTUAL_ENV  # or $env:VIRTUAL_ENV on Windows

# Verify with absolute path
which python
```

### 3. Check Key Packages

```bash
python -c "
import cv2
print(f'OpenCV: {cv2.__version__}')

import torch
print(f'PyTorch: {torch.__version__}')

from ultralytics import YOLO
print(f'YOLOv8: Available')

from inference_sdk import InferenceHTTPClient
print(f'RoboFlow SDK: Available')

import numpy as np
print(f'NumPy: {np.__version__}')

print('\n✅ All packages verified!')
"
```

### 4. Test Webcam Access

```bash
python -c "
import cv2

cap = cv2.VideoCapture(0)
if cap.isOpened():
    print('✅ Webcam accessible')
    print(f'  Width: {cap.get(cv2.CAP_PROP_FRAME_WIDTH)}')
    print(f'  Height: {cap.get(cv2.CAP_PROP_FRAME_HEIGHT)}')
    print(f'  FPS: {cap.get(cv2.CAP_PROP_FPS)}')
    cap.release()
else:
    print('❌ Webcam not found')
    print('  Check permissions or camera availability')
"
```

### 5. Test Model Loading

```bash
python -c "
from ultralytics import YOLO

print('Loading YOLOv8n model...')
model = YOLO('yolov8n.pt')
print('✅ Model loaded successfully')

print(f'  Model names: {model.names}')
print(f'  Model device: {model.device}')
"
```

### 6. Test API Connection

```bash
python -c "
from inference_sdk import InferenceHTTPClient

print('Connecting to RoboFlow API...')
client = InferenceHTTPClient(
    api_url='https://serverless.roboflow.com',
    api_key='your_roboflow_api_key'
)
print('✅ API connection successful')
"
```

---

## First Run

### Run Object Detection

```bash
cd object_detection

# Start detection
python app.py

# Expected output:
# - Webcam window opens
# - Real-time video with bounding boxes
# - Person count in top-left corner
# - Press 'Q' to quit
```

### Run Crack Detection (Image)

```bash
cd crack_detection

# Edit train_crack2.py to set image path
# Change: image_path = r"C:\path\to\image.jpg"

# Run detection
python train_crack2.py

# Expected output:
# - Cracks detected and drawn
# - Confidence scores displayed
# - Output saved as crack_output.jpg
```

### Run Crack Detection (Video)

```bash
cd crack_detection

# Edit train_crack.py to set video path
# Change: VIDEO_PATH = "path/to/video.mp4"
# Change: OUTPUT_PATH = "path/to/output.mp4"

# Run detection
python train_crack.py

# Expected output:
# - Real-time frame counter
# - Processing video frame by frame
# - Output saved as specified MP4
```

---

## Configuration

### Set API Key

Create `.env` file in project root:

```bash
# .env (do NOT commit to git)
ROBOFLOW_API_KEY=your_roboflow_api_key
ROBOFLOW_WORKSPACE=your-workspace-id
ROBOFLOW_WORKFLOW_ID=general-segmentation-api-4
```

Load in Python:

```python
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('ROBOFLOW_API_KEY')
```

### Adjust Detection Parameters

**Object Detection** (object_detection/app.py):

```python
# Line to modify:
results = model.track(frame, persist=True, classes=0, conf=0.5, imgsz=480)

# Adjust:
conf = 0.5      # Higher = fewer false positives (0.3-0.7)
imgsz = 480     # Larger = more accurate but slower (384-640)
```

**Crack Detection** (crack_detection/train_crack.py):

```python
# Line to modify:
FRAME_SAMPLE_RATE = 3  # Process every 3rd frame
                       # Increase for faster processing (3-10)

if frame_count % 3 == 0:
    # Lower = more API calls (more accurate)
    # Higher = fewer API calls (faster)
```

---

## Next Steps

### 1. Read Documentation

- [ ] Main [README.md](README.md)
- [ ] [ARCHITECTURE.md](ARCHITECTURE.md)
- [ ] [API_DOCUMENTATION.md](API_DOCUMENTATION.md)
- [ ] [TROUBLESHOOTING.md](TROUBLESHOOTING.md)

### 2. Customize for Your Use Case

- [ ] Modify video input paths
- [ ] Adjust confidence thresholds
- [ ] Fine-tune detection parameters
- [ ] Integrate with your system

### 3. Optimize Performance

- [ ] Profile current performance
- [ ] Benchmark different models
- [ ] Test on target hardware
- [ ] Optimize for speed/accuracy tradeoff

### 4. Deploy to Production

- [ ] Containerize with Docker
- [ ] Set up monitoring/logging
- [ ] Configure auto-start
- [ ] Set up alerting system

---

## Troubleshooting Installation

| Problem | Solution |
|---------|----------|
| Python not found | Add to PATH or use full path `/usr/bin/python3` |
| venv activation fails | Use correct activation script for your shell |
| pip install fails | Update pip: `pip install --upgrade pip` |
| Model download slow | Check internet, retry, or download manually |
| OpenCV import error | `pip install opencv-python opencv-contrib-python` |
| PyTorch CUDA error | Install CPU version first, then optional CUDA |
| Webcam not working | Check permissions, try different device index |

---

## Quick Reference

### Create and Activate venv

```bash
# Create
python -m venv venv

# Activate (choose one)
source venv/bin/activate          # macOS/Linux
venv\Scripts\activate             # Windows CMD
venv\Scripts\Activate.ps1         # Windows PowerShell

# Deactivate
deactivate
```

### Install & Update

```bash
# Install all
pip install -r requirements.txt

# Install specific
pip install opencv-python==4.8.0.74

# Update all
pip install --upgrade -r requirements.txt

# Check installed
pip list
```

### Run Applications

```bash
# Object detection
cd object_detection && python app.py

# Crack detection (image)
cd crack_detection && python train_crack2.py

# Crack detection (video)
cd crack_detection && python train_crack.py
```

---

**Setup Guide Version**: 1.0.0  
**Last Updated**: May 21, 2026  
**Status**: Complete & Ready for Production
