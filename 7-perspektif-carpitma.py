import cv2
import numpy as np

#resmi içeri aktarma
img = cv2.imread("images/5.1.png")
cv2.imshow("orjinal", img)
cv2.waitKey()

width = 300
height = 400

# point=1 -->  (56,2), (0,239), (429,81), (375,328)
# point2 --> (0,0), (0,height), (width, 0), (width,height)
point1 = np.float32([[56,2], [0,239], [429,81], [375,328]])
point2 = np.float32([[0,0], [0, height], [width, 0], [width,height]])

matrix = cv2.getPerspectiveTransform(point1,point2)
print(matrix)

#dönüştürülmüş resim
imgOutput = cv2.warpPerspective(img, matrix, (width,height))

cv2.imshow("donusturulmus resim", imgOutput)
cv2.waitKey()