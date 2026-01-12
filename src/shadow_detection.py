import cv2
import numpy as np

# Load your MP4 video
cap = cv2.VideoCapture("../demo.mp4")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert frame to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Shadow detection: dark areas
    _, shadow = cv2.threshold(gray, 80, 255, cv2.THRESH_BINARY_INV)

    # Show original video and shadow mask
    cv2.imshow("Original Video", frame)
    cv2.imshow("Shadow Mask", shadow)

    # Press Q to exit
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
