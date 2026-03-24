import cv2
from matplotlib import pyplot as plt
img = cv2.imread('sample.jpg')
cv2.imshow('Original', img)
for i, col in enumerate(['b', 'g', 'r']):
    plt.plot(cv2.calcHist([img], [i], None, [256], [0, 256]), color=col)
plt.show()
cv2.waitKey(0)
cv2.destroyAllWindows()