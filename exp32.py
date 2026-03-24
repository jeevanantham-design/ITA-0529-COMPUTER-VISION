import cv2
import numpy as np
s = int(input('Size: '))
img = np.ones((s, s, 3), dtype='uint8') * 255
b = s // 10
img[0:b, 0:b] = [0, 0, 0]
img[0:b, s-b:s] = [255, 0, 0]
img[s-b:s, 0:b] = [0, 255, 0]
img[s-b:s, s-b:s] = [0, 0, 255]
cv2.imshow('Boxes', img)
cv2.waitKey(0)
cv2.destroyAllWindows()