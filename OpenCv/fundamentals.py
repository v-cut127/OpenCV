import cv2
import random

img = cv2.imread('alien.png', -1)


cv2.imshow('Image', img)
cv2.waitKey(0)
cv2.destroyAllWindows()