import cv2
import numpy as np
s = int(input('Size: '))
img = np.ones((s, s, 3), dtype='uint8') * 255
cv2.rectangle(img, (s//4, s//4), (3*s//4, 3*s//4), (0, 0, 0), 2)
cv2.imshow('Rectangle', img)
cv2.waitKey(0)
cv2.destroyAllWindows()