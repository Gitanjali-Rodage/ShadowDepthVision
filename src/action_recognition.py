import cv2
import numpy as np

# Load video
cap = cv2.VideoCapture("../demo.mp4")

# Threshold for action detection in cm
THRESHOLD_CM = 2.0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert frame to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Shadow detection
    _, shadow = cv2.threshold(gray, 80, 255, cv2.THRESH_BINARY_INV)

    # Calculate shadow area
    shadow_area = np.sum(shadow == 255)

    # Distance estimation
    distance_cm = 5000 / (shadow_area + 1)

    # Action classification
    if distance_cm < THRESHOLD_CM:
        action = "Touching Face / Eating"
        color = (0,0,255)  # Red
    else:
        action = "No Action"
        color = (0,255,0)  # Green

    # Overlay distance and action
    cv2.putText(frame, f"Distance: {distance_cm:.2f} cm",
                (20,40), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
    cv2.putText(frame, f"Action: {action}",
                (20,80), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

    # Display video
    cv2.imshow("Final Output", frame)

    # Press Q to quit
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
