import cv2
import numpy as np
img = cv2.imread('sample.jpg')
cv2.imshow('Black Hat', cv2.morphologyEx(img, cv2.MORPH_BLACKHAT, np.ones((5,5), np.uint8)))
cv2.waitKey(0)
cv2.destroyAllWindows()