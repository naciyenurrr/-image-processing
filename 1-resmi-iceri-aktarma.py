#OpenCV
#pip install opencv-python
import cv2
print("OpenCV sürümü:", cv2.__version__)

#imread --> image read
#içe aktarma
img = cv2.imread("/home/furkan/Belgeler/Mindset/cv-ekim/images/1.jpg", 0) 
cv2.imshow("ilk resim penceresi", img)

cv2.waitKey(0)
cv2.destroyAllWindows()

print(img)
print(img.shape)

print(486*864)

cv2.imwrite("/home/furkan/Belgeler/Mindset/cv-ekim/images/3-mart-grayscale-image.jpg", img)
print("Grayscale image saved successfully!!")