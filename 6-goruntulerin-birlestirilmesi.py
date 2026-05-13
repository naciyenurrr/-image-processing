import cv2

img = cv2.imread("images/2.jpg")
cv2.imshow("orjinal", img)
cv2.waitKey()

#yatay
import numpy as np
hor = np.hstack((img, img))
cv2.imshow("Horizontal", hor)
cv2.waitKey()

#dikey
ver = np.vstack((img,img))
cv2.imshow("vertical", ver)
cv2.waitKey()