import cv2
import numpy as np

img1 = cv2.imread("images/cat1.jpg")
img2 = cv2.imread("images/cat2.jpg")
img3 = cv2.imread("images/cat3.jpg")
img4 = cv2.imread("images/cat4.jpg")

cv2.imshow("Cat Collage", img1)


cv2.waitKey(0)
cv2.destroyAllWindows()