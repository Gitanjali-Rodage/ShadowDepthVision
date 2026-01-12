import cv2
import numpy as np

# Load video
cap = cv2.VideoCapture("../demo.mp4")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect shadow (dark areas)
    _, shadow = cv2.threshold(gray, 80, 255, cv2.THRESH_BINARY_INV)

    # Calculate shadow area
    shadow_area = np.sum(shadow == 255)

    # Simple inverse formula for distance estimation
    distance_cm = 5000 / (shadow_area + 1)

    # Overlay distance on frame
    cv2.putText(frame, f"Distance: {distance_cm:.2f} cm",
                (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)

    # Display video and shadow mask
    cv2.imshow("Shadow Depth Vision", frame)
    cv2.imshow("Shadow Mask", shadow)

    # Press Q to quit
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
