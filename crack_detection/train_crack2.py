import os
import cv2
import numpy as np
from inference_sdk import InferenceHTTPClient

# 1. Connect
client = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key=os.environ["ROBOFLOW_API_KEY"]
)

image_path = r"C:\Work_place\projects\train\images.jpg"

img = cv2.imread(image_path)
if img is None:
    print("❌ Image not found. Check path.")
    exit()

# 2. Run workflow
result = client.run_workflow(
    workspace_name=os.environ["ROBOFLOW_WORKSPACE"],
    workflow_id="general-segmentation-api-4",
    images={"image": image_path},
    parameters={"classes": "crack"},
    use_cache=False
)

print("Raw result:", result)

# 3. Extract predictions
if not result or not isinstance(result, list):
    print("❌ Unexpected result format.")
    exit()

predictions = result[0].get("predictions", {})

if isinstance(predictions, dict):
    pred_list = predictions.get("predictions", [])
elif isinstance(predictions, list):
    pred_list = predictions
else:
    pred_list = []

print(f"✅ Found {len(pred_list)} predictions")

# 4. Draw
for pred in pred_list:
    label = pred.get("class", "unknown")
    conf  = pred.get("confidence", 0.0)

    if "points" in pred:
        pts    = [(int(p["x"]), int(p["y"])) for p in pred["points"]]
        pts_np = np.array(pts, dtype=np.int32)

        overlay = img.copy()
        cv2.fillPoly(overlay, [pts_np], (0, 0, 255))
        cv2.addWeighted(overlay, 0.35, img, 0.65, 0, img)
        cv2.polylines(img, [pts_np], isClosed=True, color=(0, 255, 0), thickness=2)

        cx = int(np.mean([p[0] for p in pts]))
        cy = int(np.mean([p[1] for p in pts]))
        cv2.putText(img, f"{label} {conf:.2f}", (cx, cy),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

    elif all(k in pred for k in ["x", "y", "width", "height"]):
        x, y = int(pred["x"]), int(pred["y"])
        w, h = int(pred["width"]), int(pred["height"])
        cv2.rectangle(img, (x - w//2, y - h//2), (x + w//2, y + h//2), (0, 255, 0), 2)
        cv2.putText(img, f"{label} {conf:.2f}", (x - w//2, y - h//2 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

# 5. Save + Show
output_path = "C:/Work_place/projects/train/crack_output.jpg"
cv2.imwrite(output_path, img)
print(f"✅ Saved: {output_path}")

cv2.namedWindow("Crack Detection", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Crack Detection", 900, 700)
cv2.imshow("Crack Detection", img)
cv2.waitKey(0)
cv2.destroyAllWindows()