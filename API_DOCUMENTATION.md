# API_DOCUMENTATION.md - API Reference Guide

# Railway Crack and Object Type Detection System
## Complete API Documentation

---

## Table of Contents

1. [YOLOv8 API](#yolov8-api)
2. [RoboFlow API](#roboflow-api)
3. [OpenCV API](#opencv-api)
4. [Data Structures](#data-structures)
5. [Error Codes](#error-codes)
6. [Examples](#examples)

---

## YOLOv8 API

### Ultralytics YOLO Module

#### Model Loading

```python
from ultralytics import YOLO

# Load model
model = YOLO('yolov8n.pt')  # Nano (fastest)
model = YOLO('yolov8s.pt')  # Small
model = YOLO('yolov8m.pt')  # Medium
model = YOLO('yolov8l.pt')  # Large (most accurate)

# Load custom trained model
custom_model = YOLO('path/to/custom_model.pt')
```

#### Detection Methods

##### `model.predict()`
Single image/video prediction without tracking

```python
results = model.predict(
    source='image.jpg',          # Image path, URL, or PIL Image
    conf=0.25,                   # Confidence threshold
    iou=0.45,                    # IoU threshold for NMS
    imgsz=640,                   # Inference image size
    half=False,                  # Use half precision
    device=None,                 # Device (cuda:0, cpu, etc.)
    augment=False,               # Augmented inference
    visualize=False,             # Visualize predictions
    agnostic_nms=False,          # Class-agnostic NMS
    classes=None,                # Filter by class
    retina_masks=False,          # High-res instance masks
    embedding=None,              # Return embeddings
)

# Access results
for result in results:
    print(result.boxes)          # Detections
    print(result.masks)          # Segmentation masks
    print(result.keypoints)      # Pose keypoints
    print(result.obb)            # Oriented bounding boxes
```

##### `model.track()`
Multi-object tracking with ID persistence

```python
results = model.track(
    source=frame,                # Video frame or stream
    persist=True,                # Persist tracking IDs
    conf=0.5,                    # Confidence threshold
    iou=0.45,                    # IoU threshold
    imgsz=640,                   # Inference size
    tracker='botsort.yaml',      # Tracker configuration
    classes=0,                   # Filter by class (0 = person)
    device=None,                 # Device
    augment=False,               # Augmented inference
    verbose=False,               # Verbose output
)

# Access tracking data
for result in results:
    boxes = result.boxes         # Detection boxes with IDs
    for box in boxes:
        xyxy = box.xyxy[0]      # [x1, y1, x2, y2]
        conf = box.conf[0]       # Confidence
        cls = box.cls[0]         # Class ID
        id = box.id[0]           # Tracking ID
```

#### Results Object Structure

```python
results[0]  # Access first result

├── boxes                     # Boxes object
│  ├── xyxy                   # Box coordinates [N, 4]
│  ├── xywh                   # Box center + size [N, 4]
│  ├── xyxyn                  # Normalized coordinates
│  ├── conf                   # Confidence scores
│  ├── cls                    # Class IDs
│  ├── id                     # Tracking IDs (if track=True)
│  └── data                   # Raw tensor
│
├── masks                     # Segmentation masks
│  ├── segments               # Polygon points
│  └── data                   # Binary masks
│
├── keypoints                 # Pose keypoints (if available)
│  ├── xy                     # Keypoint coordinates
│  ├── conf                   # Keypoint confidence
│  └── data                   # Raw keypoint data
│
├── probs                     # Classification probabilities
│
├── speed                     # Processing speed
│
└── plot()                    # Return annotated numpy array
```

#### Boxes Object Methods

```python
boxes = results[0].boxes

# Properties
boxes.xyxy      # Corner coordinates [N, 4]
boxes.xywh      # Center coordinates [N, 4]
boxes.xyxyn     # Normalized coords [N, 4]
boxes.conf      # Confidence scores [N]
boxes.cls       # Class indices [N]
boxes.id        # Tracking IDs [N] (if tracking enabled)

# Iteration
for box in boxes:
    x1, y1, x2, y2 = box.xyxy[0]    # Corner coords
    confidence = box.conf[0]         # Confidence
    class_id = int(box.cls[0])       # Class
    track_id = int(box.id[0])        # Tracking ID
```

#### Class Labels

```python
# COCO dataset classes (80 total)
COCO_CLASSES = {
    0: 'person',
    1: 'bicycle',
    2: 'car',
    3: 'motorcycle',
    4: 'airplane',
    5: 'bus',
    6: 'train',
    7: 'truck',
    # ... 73 more classes
}

# Access via model
model.names  # Dict of class names
model.names[0]  # 'person'
```

---

## RoboFlow API

### InferenceHTTPClient

#### Initialization

```python
from inference_sdk import InferenceHTTPClient

client = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key="YOUR_API_KEY"
)
```

#### Workflow Execution

```python
result = client.run_workflow(
    workspace_name="your-workspace-id",        # Workspace ID
    workflow_id="general-segmentation-api-4",  # Workflow ID
    images={
        "image": "path/to/image.jpg"      # Image path or URL
        # or
        # "image": "data:image/jpeg;base64,..."  # Base64 encoded
    },
    parameters={
        "classes": "crack",                # Target class
        # Additional workflow parameters
    },
    use_cache=False                        # Disable caching
)

return result  # List of prediction results
```

#### Response Format

```python
# result is a list
result = [
    {
        "predictions": {
            "predictions": [
                {
                    "class": "crack",
                    "confidence": 0.92,
                    "x": 150,
                    "y": 100,
                    "width": 200,
                    "height": 150,
                    "points": [
                        {"x": 100, "y": 50},
                        {"x": 200, "y": 60},
                        {"x": 210, "y": 150},
                        {"x": 110, "y": 140}
                    ]
                }
            ]
        }
    }
]
```

#### Error Handling

```python
try:
    result = client.run_workflow(...)
except Exception as e:
    print(f"API Error: {e}")
    # Handle error appropriately
```

### Base64 Image Encoding

```python
import cv2
import base64

def frame_to_base64(frame):
    """Convert OpenCV frame to Base64 string"""
    _, buffer = cv2.imencode(".jpg", frame)
    b64_string = base64.b64encode(buffer).decode("utf-8")
    return f"data:image/jpeg;base64,{b64_string}"

# Usage
frame = cv2.imread('image.jpg')
base64_image = frame_to_base64(frame)

result = client.run_workflow(
    ...,
    images={"image": base64_image}
)
```

---

## OpenCV API

### Video Capture

```python
import cv2

# Open webcam
cap = cv2.VideoCapture(0)  # 0 = default webcam

# Open video file
cap = cv2.VideoCapture('video.mp4')

# Check if opened successfully
if not cap.isOpened():
    print("Error: Cannot open video source")

# Read frame
ret, frame = cap.read()  # ret = success, frame = image

# Get properties
fps = int(cap.get(cv2.CAP_PROP_FPS))
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

# Release resources
cap.release()
```

### Video Writer

```python
import cv2

# Define codec
fourcc = cv2.VideoWriter_fourcc(*'mp4v')  # MP4
# or
fourcc = cv2.VideoWriter_fourcc(*'MJPG')  # MJPEG
# or
fourcc = cv2.VideoWriter_fourcc(*'XVID')  # XVID

# Create writer
out = cv2.VideoWriter(
    'output.mp4',
    fourcc,
    fps=30,
    frameSize=(width, height)
)

# Write frames
out.write(frame)

# Release
out.release()
```

### Drawing Functions

```python
import cv2

# Rectangle
cv2.rectangle(
    frame,
    (x1, y1),              # Top-left corner
    (x2, y2),              # Bottom-right corner
    (B, G, R),             # Color (BGR)
    thickness=2            # Line thickness
)

# Filled polygon
points = np.array([[x1, y1], [x2, y2], [x3, y3]], dtype=np.int32)
cv2.fillPoly(frame, [points], (B, G, R))

# Polygon outline
cv2.polylines(
    frame,
    [points],
    isClosed=True,
    color=(B, G, R),
    thickness=2
)

# Circle
cv2.circle(
    frame,
    (center_x, center_y),
    radius,
    (B, G, R),
    thickness=-1  # -1 for filled
)

# Text
cv2.putText(
    frame,
    "Text",
    (x, y),                          # Position
    cv2.FONT_HERSHEY_SIMPLEX,        # Font
    fontScale=1,                     # Size
    color=(B, G, R),
    thickness=2
)

# Line
cv2.line(
    frame,
    (x1, y1),
    (x2, y2),
    (B, G, R),
    thickness=2
)
```

### Image Operations

```python
import cv2

# Read image
img = cv2.imread('image.jpg')
img_gray = cv2.imread('image.jpg', cv2.IMREAD_GRAYSCALE)

# Write image
cv2.imwrite('output.jpg', img)

# Resize
img_resized = cv2.resize(img, (width, height))
img_resized = cv2.resize(img, (0, 0), fx=0.5, fy=0.5)

# Encode to JPEG
_, buffer = cv2.imencode('.jpg', img)

# Decode from buffer
img = cv2.imdecode(buffer, cv2.IMREAD_COLOR)

# Color conversion
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
```

### Display Functions

```python
import cv2

# Create window
cv2.namedWindow('window_name', cv2.WINDOW_NORMAL)
cv2.resizeWindow('window_name', 800, 600)

# Display image
cv2.imshow('window_name', frame)

# Wait for key press (ms)
key = cv2.waitKey(1)  # 1 = 1ms
if key & 0xFF == ord('q'):
    break

# Destroy window
cv2.destroyWindow('window_name')
cv2.destroyAllWindows()
```

---

## Data Structures

### Detection Result

```python
{
    'boxes': {
        'xyxy': [[x1, y1, x2, y2], ...],      # Corner coordinates
        'conf': [0.95, 0.87, ...],             # Confidence scores
        'cls': [0, 0, ...],                    # Class IDs
        'id': [1, 2, ...]                      # Tracking IDs (if tracking)
    },
    'image': numpy.ndarray                     # Original image
}
```

### Crack Detection Result

```python
{
    'class': 'crack',
    'confidence': 0.92,
    'x': 150,                                  # Center X
    'y': 100,                                  # Center Y
    'width': 200,
    'height': 150,
    'points': [                                # Polygon vertices
        {'x': 100, 'y': 50},
        {'x': 200, 'y': 60},
        ...
    ]
}
```

---

## Error Codes

### YOLOv8 Errors

| Error | Cause | Solution |
|-------|-------|----------|
| Model load error | Model file missing | Download via `YOLO('yolov8n.pt')` |
| Inference error | Invalid input | Check frame format and size |
| CUDA error | GPU not available | Switch to CPU or install CUDA |
| Memory error | Insufficient memory | Reduce input size or batch size |

### RoboFlow Errors

| Error | Cause | Solution |
|-------|-------|----------|
| 401 Unauthorized | Invalid API key | Verify API key in RoboFlow dashboard |
| 403 Forbidden | No permission | Check workspace access rights |
| 404 Not Found | Workflow not found | Verify workflow ID |
| 429 Rate limit | Too many requests | Implement request throttling |
| 500 Server error | API error | Retry or contact support |

### OpenCV Errors

| Error | Cause | Solution |
|-------|-------|----------|
| Cannot open video | File not found/corrupt | Check file path and format |
| Camera not found | Webcam unavailable | Check camera permissions |
| Write error | Codec issue | Use different codec or format |

---

## Examples

### Example 1: Real-Time Person Tracking

```python
import cv2
from ultralytics import YOLO

# Initialize
model = YOLO('yolov8n.pt')
webcamera = cv2.VideoCapture(0)

while True:
    success, frame = webcamera.read()
    if not success:
        break
    
    # Track people
    results = model.track(frame, persist=True, classes=0, conf=0.5)
    
    # Annotate
    annotated_frame = results[0].plot()
    
    # Count
    count = len(results[0].boxes)
    cv2.putText(annotated_frame, f"People: {count}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    
    # Display
    cv2.imshow("Tracking", annotated_frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

webcamera.release()
cv2.destroyAllWindows()
```

### Example 2: Crack Detection from Image

```python
import cv2
from inference_sdk import InferenceHTTPClient

# Initialize API
client = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key="YOUR_API_KEY"
)

# Load image
img = cv2.imread('railway.jpg')

# Run inference
result = client.run_workflow(
    workspace_name="your-workspace-id",
    workflow_id="general-segmentation-api-4",
    images={"image": 'railway.jpg'},
    parameters={"classes": "crack"},
    use_cache=False
)

# Parse predictions
predictions = result[0].get("predictions", {}).get("predictions", [])

# Draw predictions
for pred in predictions:
    if "points" in pred:
        pts = [(int(p["x"]), int(p["y"])) for p in pred["points"]]
        pts_np = np.array(pts, dtype=np.int32)
        cv2.polylines(img, [pts_np], True, (0, 255, 0), 2)
        cv2.putText(img, f"{pred['class']} {pred['confidence']:.2f}",
                    tuple(pts[0]), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)

# Save
cv2.imwrite('output.jpg', img)
```

---

**Documentation Version**: 1.0.0  
**Last Updated**: May 21, 2026
