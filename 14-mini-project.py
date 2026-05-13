import cv2
import matplotlib.pyplot as plt 
print("kütüphaneler başarılı bir şekilde import edildi.")

#Resmi siyah-beyaz olarak içe aktaralım.. 
img = cv2.imread("images/15.jpeg",0) #grayscale
print(img)


#Resmi çizdirellim(ekranda gösterelim)
cv2.imshow("Resim", img)
cv2.waitKey(0)
#cv2.destroyAllWindows()

#Resmin boyutlarına bir bakalım 
print(img.shape)

#resmi 4/5 oranında yeniden boyutlandıralım ve resmi ekrana bastıralım
imgResized = cv2.resize(img, (int(img.shape[1]*4/5), int(img.shape[0]*4/5)))
cv2.imshow("Yeniden boyutlandirildi", imgResized)
cv2.waitKey(0)

#Orjinal resmin üstüne bir yazı ekleyelim. Kedi ve köpek gibi.. 
cv2.putText(img, "Kopek", (100,10), cv2.FONT_HERSHEY_COMPLEX, 1, (0,0,0))
cv2.putText(img, "Kedi", (10,150), cv2.FONT_HERSHEY_COMPLEX, 1, (0,0,0))
cv2.imshow("Kopek ve kedi yazisi", img)
cv2.waitKey(0)

#orjinal resme 50 threshold değeri üzerindeki beyaz yap ve threshold değerinin altındakileri siyah yap
#thresh_binary yöntemini kullanalım..
_, thresh_img = cv2.threshold(img, thresh = 50, maxval = 255, type = cv2.THRESH_BINARY)
cv2.imshow("Threshold", thresh_img)
cv2.waitKey(0)

#orjinal resme gaussian bulanıklaştırma uygula ve resmi ekranda göster
gb = cv2.GaussianBlur(img, ksize = (3,3), sigmaX = 7)
cv2.imshow("Gaussian Blur", gb)
cv2.waitKey(0)

#Orjinal resme laplacian gradyan uygula ve resmi ekranda göster
laplacian = cv2.Laplacian(img, ddepth = cv2.CV_64F)
cv2.imshow("Laplacian", laplacian)
cv2.waitKey(0)

#orjinal resmin histogramını çizdir 
img_hist = cv2.calcHist([img], channels = [0], mask = None, histSize = [256], ranges = [0,256])
plt.figure()
plt.plot(img_hist)
plt.show()