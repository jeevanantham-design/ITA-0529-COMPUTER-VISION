import cv2
import numpy as np
img = cv2.imread('sample.jpg')
pts1 = np.float32([[50,50],[200,50],[50,200]])
pts2 = np.float32([[10,100],[200,50],[100,250]])
cv2.imshow('Original', img)
cv2.imshow('Affine Transformed', cv2.warpAffine(img, cv2.getAffineTransform(pts1, pts2), (img.shape[1], img.shape[0])))
cv2.waitKey(0)
cv2.destroyAllWindows()