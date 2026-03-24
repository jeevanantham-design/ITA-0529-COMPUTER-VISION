import cv2
import pytesseract
cap = cv2.VideoCapture('sample.mp4')
while cap.isOpened():
    ret, frame = cap.read()
    if not ret: break
    print(pytesseract.image_to_string(frame))
cap.release()