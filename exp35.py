import cv2
t = input('Text: ')
img = cv2.imread('sample.jpg')
cv2.putText(img, t, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
cv2.imshow('Text', img)
cv2.waitKey(0)
cv2.destroyAllWindows()