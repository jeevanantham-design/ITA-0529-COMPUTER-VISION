import cv2
img = cv2.imread('sample.jpg')
wm = cv2.resize(cv2.imread('sample.jpg'), (100, 100))
h, w = img.shape[:2]
roi = img[h-110:h-10, w-110:w-10]
result = cv2.addWeighted(roi, 1, wm, 0.3, 0)
img[h-110:h-10, w-110:w-10] = result
cv2.imshow('Watermarked', img)
cv2.waitKey(0)
cv2.destroyAllWindows()