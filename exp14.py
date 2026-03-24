import cv2
import numpy as np
img = cv2.imread('sample.jpg')
pts1 = np.float32([[56,65],[368,52],[28,387],[389,390]])
pts2 = np.float32([[0,0],[300,0],[0,300],[300,300]])
cv2.imshow('Original', img)
cv2.imshow('Perspective Transformed', cv2.warpPerspective(img, cv2.getPerspectiveTransform(pts1, pts2), (300, 300)))
cv2.waitKey(0)
cv2.destroyAllWindows()