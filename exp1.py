import cv2
img = cv2.imread('sample.jpg')
cv2.imshow('Original', img)
cv2.imshow('Gray', cv2.cvtColor(img, cv2.COLOR_BGR2GRAY))
cv2.imwrite('gray_sample.jpg', cv2.cvtColor(img, cv2.COLOR_BGR2GRAY))
print('Dimensions:', img.shape)
cv2.waitKey(0)
cv2.destroyAllWindows()