import os
import cv2
import numpy as np
import base64
from inference_sdk import InferenceHTTPClient

client = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key=os.environ["ROBOFLOW_API_KEY"]
)

# ── Change this to your video file path ──────────────────────
VIDEO_PATH = "C:/Work_place/projects/train/crack_video.mp4"
OUTPUT_PATH = "C:/Work_place/projects/train/crack_output_video.mp4"
# ─────────────────────────────────────────────────────────────

def frame_to_base64(frame):
    _, buffer = cv2.imencode(".jpg", frame)
    return base64.b64encode(buffer).decode("utf-8")

def draw_predictions(frame, pred_list):
    for pred in pred_list:
        label = pred.get("class", "unknown")
        conf  = pred.get("confidence", 0.0)

        if "points" in pred:
            pts    = [(int(p["x"]), int(p["y"])) for p in pred["points"]]
            pts_np = np.array(pts, dtype=np.int32)

            overlay = frame.copy()
            cv2.fillPoly(overlay, [pts_np], (0, 0, 255))
            cv2.addWeighted(overlay, 0.35, frame, 0.65, 0, frame)
            cv2.polylines(frame, [pts_np], isClosed=True,
                          color=(0, 255, 0), thickness=2)

            cx = int(np.mean([p[0] for p in pts]))
            cy = int(np.mean([p[1] for p in pts]))
            cv2.putText(frame, f"{label} {conf:.2f}", (cx, cy),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

        elif all(k in pred for k in ["x", "y", "width", "height"]):
            x, y = int(pred["x"]), int(pred["y"])
            w, h = int(pred["width"]), int(pred["height"])
            cv2.rectangle(frame,
                          (x - w//2, y - h//2),
                          (x + w//2, y + h//2),
                          (0, 255, 0), 2)
            cv2.putText(frame, f"{label} {conf:.2f}",
                        (x - w//2, y - h//2 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    return frame


# ── Open video ────────────────────────────────────────────────
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Video not found. Check path.")
    exit()

# Video properties
fps    = int(cap.get(cv2.CAP_PROP_FPS)) or 25
width  = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
total  = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

print(f"✅ Video loaded — {width}x{height} @ {fps}fps | {total} frames")

# ── Output video writer ───────────────────────────────────────
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out    = cv2.VideoWriter(OUTPUT_PATH, fourcc, fps, (width, height))

cv2.namedWindow("Crack Detection - Video", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Crack Detection - Video", 900, 700)

frame_count   = 0
last_pred_list = []

print("✅ Processing — press Q to quit early")

while True:
    ret, frame = cap.read()
    if not ret:
        print("✅ Video finished.")
        break

    frame_count += 1
    print(f"Processing frame {frame_count}/{total}", end="\r")

    # ── Call API every 3rd frame ──────────────────────────────
    if frame_count % 3 == 0:
        try:
            b64 = frame_to_base64(frame)

            result = client.run_workflow(
                workspace_name=os.environ["ROBOFLOW_WORKSPACE"],
                workflow_id="general-segmentation-api-4",
                images={"image": f"data:image/jpeg;base64,{b64}"},
                parameters={"classes": "crack"},
                use_cache=False
            )

            predictions = result[0].get("predictions", {})

            if isinstance(predictions, dict):
                last_pred_list = predictions.get("predictions", [])
            elif isinstance(predictions, list):
                last_pred_list = predictions
            else:
                last_pred_list = []

        except Exception as e:
            print(f"\n⚠️ API error frame {frame_count}: {e}")

    # ── Draw + write + show ───────────────────────────────────
    frame = draw_predictions(frame, last_pred_list)

    out.write(frame)                              # save to output video
    cv2.imshow("Crack Detection - Video", frame)  # show live window

    if cv2.waitKey(1) & 0xFF == ord("q"):
        print("\n⛔ Stopped early by user.")
        break

cap.release()
out.release()
cv2.destroyAllWindows()

print(f"\n✅ Output saved to: {OUTPUT_PATH}")