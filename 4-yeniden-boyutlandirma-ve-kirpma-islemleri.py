import cv2

img = cv2.imread("images/2.jpg")
print("Resim boyutu:", img.shape)
print(658*960)

cv2.imshow("Orjinal resim", img)
cv2.waitKey(0)

imgResized = cv2.resize(img, (400,400))
print("Resized img shape: ", imgResized.shape)

cv2.imshow("Img Resized: ", imgResized)
cv2.waitKey(0)


#kırp 
imgCropped = img[300:400, 300:600]
cv2.imshow("Cropped img:",imgCropped)
cv2.waitKey(0)