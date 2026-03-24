import cv2
cap = cv2.VideoCapture('sample.mp4')
frames = []
while cap.isOpened():
    ret, frame = cap.read()
    if not ret: break
    frames.append(frame)
for frame in reversed(frames):
    cv2.imshow('Reverse Slow', frame)
    if cv2.waitKey(100) & 0xFF == 27: break
cap.release()
cv2.destroyAllWindows()