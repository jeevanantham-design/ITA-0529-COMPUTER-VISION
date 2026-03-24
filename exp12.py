import cv2
img = cv2.imread('sample.jpg')
cv2.imshow('Original', img)
cv2.imshow('Rotated 270 CW', cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE))
cv2.waitKey(0)
cv2.destroyAllWindows()