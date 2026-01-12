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

    # Shadow detection
    _, shadow = cv2.threshold(gray, 80, 255, cv2.THRESH_BINARY_INV)

    # Convert shadow mask to heatmap
    heatmap = cv2.applyColorMap(shadow, cv2.COLORMAP_JET)

    # Display original video and heatmap
    cv2.imshow("Original Video", frame)
    cv2.imshow("Shadow Heatmap", heatmap)

    # Press Q to quit
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
