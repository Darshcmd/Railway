# TROUBLESHOOTING.md - Common Issues & Solutions

# Railway Crack and Object Type Detection System
## Comprehensive Troubleshooting Guide

---

## Table of Contents

1. [Installation Issues](#installation-issues)
2. [Object Detection Issues](#object-detection-issues)
3. [Crack Detection Issues](#crack-detection-issues)
4. [Performance Issues](#performance-issues)
5. [Common Error Messages](#common-error-messages)
6. [Platform-Specific Solutions](#platform-specific-solutions)
7. [Getting Help](#getting-help)

---

## Installation Issues

### Issue: Python Version Error

**Error**: `Python 3.8+ required` or `SyntaxError: invalid syntax`

**Cause**: Using Python 3.7 or older

**Solution**:
```bash
# Check Python version
python --version

# Install Python 3.8+
# macOS (using Homebrew)
brew install python@3.10

# Windows
# Download from python.org

# Linux (Ubuntu)
sudo apt-get install python3.10 python3.10-venv

# Set as default
alias python=python3.10
```

### Issue: Virtual Environment Not Working

**Error**: `command not found: activate` or environment not activating

**Cause**: Virtual environment not created or activated properly

**Solution**:
```bash
# Recreate virtual environment
rm -rf venv
python -m venv venv

# Activate correctly
# macOS/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate

# Verify activation (should show (venv) prefix in terminal)
which python  # Should show venv path
```

### Issue: pip install Fails

**Error**: `ERROR: Could not find a version that satisfies the requirement`

**Cause**: Package not found or version conflict

**Solution**:
```bash
# Upgrade pip, setuptools, wheel
pip install --upgrade pip setuptools wheel

# Clear pip cache
pip cache purge

# Install with specific version
pip install opencv-python==4.8.0.74

# Or install from requirements.txt
pip install -r requirements.txt

# Check for conflicts
pip check
```

### Issue: CUDA/GPU Support Not Working

**Error**: CUDA out of memory or GPU not detected

**Cause**: Wrong PyTorch/CUDA version or insufficient GPU memory

**Solution**:
```bash
# Uninstall PyTorch
pip uninstall torch torchvision torchaudio

# Install CPU version (recommended for beginners)
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# Or install CUDA 11.8 version
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Verify installation
python -c "import torch; print(torch.cuda.is_available())"
```

---

## Object Detection Issues

### Issue: Webcam Not Detected

**Error**: `Error: Could not open webcam.` or camera appears black

**Cause**: 
- Camera permissions not granted
- Wrong camera device index
- Camera already in use
- Incompatible camera format

**Solution**:

**macOS:**
```bash
# Grant camera permissions in System Preferences
# System Preferences → Security & Privacy → Camera → Allow Terminal

# Test webcam
python -c "
import cv2
cap = cv2.VideoCapture(0)
if cap.isOpened():
    print('✅ Camera working')
else:
    print('❌ Camera not found')
cap.release()
"

# Try different camera indices
for i in range(5):
    cap = cv2.VideoCapture(i)
    if cap.isOpened():
        print(f'Camera found at index {i}')
        cap.release()
```

**Windows:**
```bash
# Check camera in Device Manager
# Settings → Privacy & Security → Camera

# Run in administrator mode if needed
# Right-click Command Prompt → Run as administrator
```

**Linux:**
```bash
# Check camera permissions
ls -la /dev/video*

# Add user to video group
sudo usermod -a -G video $USER

# Restart terminal or system for changes to take effect
```

### Issue: YOLOv8 Model Download Fails

**Error**: `HTTPError 403 Forbidden` or timeout during model download

**Cause**:
- Internet connection issue
- RoboFlow server down
- Firewall blocking downloads

**Solution**:
```bash
# Check internet connection
ping 8.8.8.8

# Clear YOLOv8 cache
rm -rf ~/.cache/torch/hub/ultralytics_yolov8_models

# Manually download model
python -c "
from ultralytics import YOLO
import os

# Set download directory
os.makedirs('models', exist_ok=True)
model = YOLO('yolov8n.pt')
print('✅ Model downloaded')
"

# Use pre-downloaded model
model = YOLO('./models/yolov8n.pt')
```

### Issue: Low FPS / Slow Performance

**Error**: FPS counter shows < 10 fps

**Cause**:
- Using large YOLOv8 model (yolov8l)
- High resolution input (640×640)
- CPU instead of GPU
- Other processes consuming resources

**Solution**:
```python
# 1. Switch to smaller model
model = YOLO('yolov8n.pt')  # Nano is fastest

# 2. Reduce input resolution
results = model.track(frame, imgsz=384, conf=0.5)

# 3. Lower confidence threshold
results = model.track(frame, conf=0.3)

# 4. Use GPU if available
import torch
print(f"GPU Available: {torch.cuda.is_available()}")
model.to('cuda:0')

# 5. Close other applications
# Free up system resources
```

### Issue: Tracking IDs Not Persistent

**Error**: Person ID changes every frame

**Cause**: `persist=True` not enabled or tracking parameters incorrect

**Solution**:
```python
# Make sure persist=True is enabled
results = model.track(
    frame,
    persist=True,  # ← IMPORTANT
    classes=0,
    conf=0.5
)

# Adjust tracking parameters if needed
results = model.track(
    frame,
    persist=True,
    classes=0,
    conf=0.6,      # Higher confidence = more stable tracking
    iou=0.45       # Adjust IoU threshold
)
```

### Issue: False Positives (Detecting Non-Person Objects)

**Error**: Bounding boxes appear on non-person objects

**Cause**: Confidence threshold too low

**Solution**:
```python
# Increase confidence threshold
results = model.track(
    frame,
    persist=True,
    classes=0,
    conf=0.7  # Increase from 0.5
)

# Use larger, more accurate model
model = YOLO('yolov8m.pt')  # Medium model instead of Nano

# Increase input resolution
results = model.track(frame, imgsz=640, conf=0.7)
```

---

## Crack Detection Issues

### Issue: API Connection Failed

**Error**: 
```
Error: Could not reach the API
requests.exceptions.ConnectionError
RoboflowAPIConnectionError
```

**Cause**:
- Internet connection down
- API server unavailable
- Firewall blocking HTTPS requests
- Incorrect API URL

**Solution**:
```bash
# Check internet connection
ping google.com
ping serverless.roboflow.com

# Test API directly
curl -I https://serverless.roboflow.com

# Check firewall settings
# macOS: System Preferences → Security & Privacy → Firewall
# Windows: Windows Defender Firewall

# Verify API endpoint
python -c "
from inference_sdk import InferenceHTTPClient
client = InferenceHTTPClient(
    api_url='https://serverless.roboflow.com',
    api_key='YOUR_API_KEY'
)
print('✅ API connection successful')
"
```

### Issue: Invalid API Key

**Error**: 
```
401 Unauthorized
Invalid API key
```

**Cause**: Wrong API key or key has expired

**Solution**:
```bash
# Verify API key format
# Should be: your_roboflow_api_key (example)

# Get new API key from RoboFlow
# 1. Visit https://roboflow.com/
# 2. Login to your account
# 3. Go to Settings → API
# 4. Copy your API key

# Update in your script
client = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key="YOUR_NEW_API_KEY"  # ← Update here
)

# Or set as environment variable
export ROBOFLOW_API_KEY="YOUR_API_KEY"
```

### Issue: Image Not Found

**Error**: 
```
❌ Image not found. Check path.
```

**Cause**: Image file path is incorrect or file doesn't exist

**Solution**:
```python
import os

# Check file exists
image_path = r"C:\Work_place\projects\train\images.jpg"

if os.path.exists(image_path):
    print("✅ File found")
else:
    print("❌ File not found")
    print(f"Current directory: {os.getcwd()}")
    print("Files in directory:")
    for f in os.listdir():
        print(f"  - {f}")

# Use absolute path
image_path = os.path.abspath("images.jpg")

# Or relative path from script location
import pathlib
image_path = pathlib.Path(__file__).parent / "images.jpg"

# Test with online image
image_url = "https://example.com/image.jpg"
img = cv2.imread(image_url)
```

### Issue: Video Processing Very Slow

**Error**: Processing takes hours for short video

**Cause**: 
- Processing every frame instead of sampling
- High resolution video
- API rate limiting

**Solution**:
```python
# 1. Increase frame sampling rate
FRAME_SAMPLE_RATE = 3  # Process every 3rd frame instead of all

if frame_count % FRAME_SAMPLE_RATE == 0:
    result = client.run_workflow(...)

# 2. Reduce resolution before sending to API
frame_small = cv2.resize(frame, (480, 480))
b64 = frame_to_base64(frame_small)

# 3. Check RoboFlow rate limits
# Free tier: 100 requests/minute
# Upgrade tier for more requests

# 4. Process video in parallel (advanced)
# Use multiprocessing to process multiple frames
```

### Issue: Predictions Not Found

**Error**: 
```
No predictions found
predictions = []
```

**Cause**:
- No cracks detected in image
- Incorrect response format
- API returning empty results

**Solution**:
```python
# Check raw response
print("Raw result:", result)
print("Result type:", type(result))

# Verify response structure
if result and isinstance(result, list) and len(result) > 0:
    print("Result[0] keys:", result[0].keys())
    print("Predictions:", result[0].get("predictions"))
else:
    print("Unexpected result format")

# Try simpler test image
# Use image with clear, visible cracks
# Or use the same image that worked in tests

# Check if class filter is correct
parameters={"classes": "crack"}  # Must match trained class

# Lower confidence threshold if needed
# Some valid predictions might be filtered
```

### Issue: Unexpected Result Format

**Error**:
```
❌ Unexpected result format.
```

**Cause**: API response structure different than expected

**Solution**:
```python
# Debug the response structure
result = client.run_workflow(...)

# Print full result
import json
print(json.dumps(result, indent=2))

# Check each level
if isinstance(result, list):
    print(f"Result is list with {len(result)} items")
    if len(result) > 0:
        print(f"First item type: {type(result[0])}")
        print(f"First item keys: {result[0].keys()}")
        
        predictions = result[0].get("predictions", {})
        print(f"Predictions type: {type(predictions)}")
        
        if isinstance(predictions, dict):
            pred_list = predictions.get("predictions", [])
        elif isinstance(predictions, list):
            pred_list = predictions
        else:
            pred_list = []
        
        print(f"Prediction list: {pred_list}")
```

---

## Performance Issues

### Issue: High Memory Usage

**Error**: Application uses 2GB+ RAM or crashes with MemoryError

**Cause**:
- Large model loaded (yolov8l)
- High resolution frames (1080p+)
- Memory leak in frame processing
- GPU running out of memory

**Solution**:
```python
# 1. Use smaller model
model = YOLO('yolov8n.pt')  # Smallest model

# 2. Reduce frame resolution
frame_resized = cv2.resize(frame, (480, 480))

# 3. Clear unused variables
del frame
del results

# 4. Use garbage collection
import gc
gc.collect()

# 5. Monitor memory
import psutil
process = psutil.Process()
print(f"Memory: {process.memory_info().rss / 1024 / 1024:.1f} MB")

# 6. Use CPU instead of GPU to avoid GPU memory issues
model.to('cpu')
```

### Issue: CPU at 100% / System Freezes

**Error**: Computer becomes unresponsive

**Cause**:
- Model inference taking too long
- Infinite loop in code
- Too many threads

**Solution**:
```bash
# Check processes
# macOS/Linux
top -o %CPU

# Windows
tasklist /o csv

# Kill stuck process
kill -9 PID

# Limit CPU usage (Linux)
cpulimit -l 50 python app.py
```

```python
# 1. Add delays to prevent CPU spinning
import time
time.sleep(0.01)  # 10ms delay

# 2. Use smaller model and resolution
model = YOLO('yolov8n.pt')
results = model.track(frame, imgsz=384, conf=0.5)

# 3. Process fewer frames
if frame_count % 3 == 0:
    results = model.track(frame)

# 4. Use threading for I/O operations
import threading
def save_video():
    # Move to separate thread
    pass
```

### Issue: Inconsistent Performance / Jitter

**Error**: FPS varies wildly (10 to 30 fps)

**Cause**:
- API requests causing latches
- Garbage collection pauses
- System interrupts
- Network latency

**Solution**:
```python
# 1. Cache predictions
last_predictions = []
if frame_count % 3 == 0:
    last_predictions = client.run_workflow(...)
else:
    predictions = last_predictions

# 2. Use threading for API calls
import threading
def fetch_predictions():
    global last_predictions
    last_predictions = client.run_workflow(...)

thread = threading.Thread(target=fetch_predictions, daemon=True)
thread.start()

# 3. Disable garbage collection temporarily
import gc
gc.disable()
# ... processing ...
gc.collect()  # Collect once at the end
```

---

## Common Error Messages

| Error | Cause | Fix |
|-------|-------|-----|
| `ModuleNotFoundError: No module named 'cv2'` | OpenCV not installed | `pip install opencv-python` |
| `ModuleNotFoundError: No module named 'ultralytics'` | YOLOv8 not installed | `pip install ultralytics` |
| `ModuleNotFoundError: No module named 'inference_sdk'` | RoboFlow SDK not installed | `pip install inference-sdk` |
| `torch.cuda.OutOfMemoryError` | GPU memory full | Switch to CPU or reduce batch size |
| `FileNotFoundError: [Errno 2] No such file or directory` | File not found | Check file path |
| `ConnectionError: HTTPConnectionPool is full` | Too many concurrent connections | Add delays between requests |
| `TimeoutError: timed out` | API request took too long | Retry or increase timeout |
| `ValueError: not enough values to unpack` | Unexpected data format | Check data structure |

---

## Platform-Specific Solutions

### macOS Issues

#### Issue: Camera Permission Denied

```bash
# System Preferences → Security & Privacy → Camera
# Allow Terminal/Python to access camera

# Or use command line
sqlite3 ~/Library/Application\ Support/com.apple.sharedfilelist.plist \
  "INSERT OR REPLACE INTO access VALUES ('kTCCServiceCamera','com.apple.Terminal',0,1,1,NULL,NULL);"
```

#### Issue: Model Download Slow

```bash
# Use faster mirror or proxy
# Set environment variable
export TORCH_HOME=/faster/path/torch

# Manually download and use local model
python -c "
from ultralytics import YOLO
model = YOLO('/local/path/yolov8n.pt')
"
```

### Windows Issues

#### Issue: DLL Load Failed

**Error**: `DLL load failed while importing cv2`

```bash
# Reinstall OpenCV
pip uninstall opencv-python
pip install opencv-python-headless

# Or install full version
pip install opencv-python
```

#### Issue: Path Issues

```python
# Use raw strings for paths
path = r"C:\Users\Name\videos\video.mp4"

# Or use pathlib
from pathlib import Path
path = Path("C:/Users/Name/videos/video.mp4")

# Avoid backslashes
path = "C:/Users/Name/videos/video.mp4"
```

### Linux Issues

#### Issue: Camera Permissions

```bash
# Add user to video group
sudo usermod -a -G video $USER

# Apply changes immediately
newgrp video

# Check permissions
cat /etc/group | grep video
```

#### Issue: OpenGL Error with CV2

```bash
# Install required libraries
sudo apt-get install libsm6 libxext6 libxrender-dev

# Or use headless version
pip install opencv-python-headless
```

---

## Getting Help

### Debug Mode

```python
import logging

# Enable debug logging
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('debug.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

# Use in code
logger.debug("Starting detection")
logger.info("Found 5 people")
logger.warning("Low confidence detection")
logger.error("API connection failed")
```

### Check System Info

```python
import platform
import cv2
import torch
from ultralytics import YOLO

print(f"OS: {platform.system()} {platform.release()}")
print(f"Python: {platform.python_version()}")
print(f"OpenCV: {cv2.__version__}")
print(f"PyTorch: {torch.__version__}")
print(f"CUDA Available: {torch.cuda.is_available()}")

try:
    model = YOLO('yolov8n.pt')
    print("✅ YOLOv8 working")
except Exception as e:
    print(f"❌ YOLOv8 error: {e}")
```

### Report Issues

When reporting issues, provide:
1. **Full error message** (copy-paste from terminal)
2. **System info** (OS, Python version, hardware)
3. **Reproduction steps** (exact commands run)
4. **Expected vs actual behavior**
5. **Screenshots/logs** (if applicable)

---

**Document Version**: 1.0.0  
**Last Updated**: May 21, 2026  
**Status**: Complete
