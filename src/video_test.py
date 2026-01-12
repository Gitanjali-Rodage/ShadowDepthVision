import cv2

# Load your video
cap = cv2.VideoCapture("../demo.mp4")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    cv2.imshow("Video Test", frame)

    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
