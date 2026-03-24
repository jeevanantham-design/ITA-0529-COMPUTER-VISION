import cv2
img = cv2.imread('sample.jpg', 0)
_, th1 = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
cv2.imshow('Thresholded', th1)
cv2.waitKey(0)
cv2.destroyAllWindows()