import cv2
import numpy as np
img = cv2.imread('sample.jpg')
mask = cv2.inRange(img, np.array([100, 100, 100]), np.array([255, 255, 255]))
res = cv2.bitwise_and(img, img, mask=cv2.bitwise_not(mask))
cv2.imshow('Foreground Subtracted', res)
cv2.waitKey(0)
cv2.destroyAllWindows()