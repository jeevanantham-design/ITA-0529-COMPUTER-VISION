import cv2
img = cv2.imread('sample.jpg')
roi = img[100:300, 100:300]
img[400:600, 400:600] = roi
cv2.imshow('ROI Paste', img)
cv2.waitKey(0)
cv2.destroyAllWindows()