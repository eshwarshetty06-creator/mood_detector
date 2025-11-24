from deepface import DeepFace
import cv2
import time

print("✅ Script started")

# Start webcam
cam = cv2.VideoCapture(0)
if not cam.isOpened():
    print("❌ Could not open webcam.")
    exit()

print("🟢 Webcam connected. Starting in 3 seconds...")
time.sleep(3)

print("⏳ Loading AI model (only once — may take a minute)...")

while True:
    ret, frame = cam.read()
    if not ret:
        print("⚠️ No frame captured. Exiting.")
        break

    try:
        result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
        if isinstance(result, list):
            result = result[0]
        emotion = result.get('dominant_emotion', 'neutral')
        cv2.putText(frame, f"Mood: {emotion}", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    except Exception as e:
        print("⚠️ No face detected or error:", e)
        cv2.putText(frame, "No face detected", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    cv2.imshow("Mood Detection", frame)

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
print("🛑 Mood Detection stopped.")
