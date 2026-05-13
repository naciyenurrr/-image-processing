import cv2
import numpy as np

#resim oluşturma
img = np.zeros((512,512,3), np.uint8)
print(img.shape)

cv2.imshow("Siyah", img)
cv2.waitKey()

#çizgi 
cv2.line(img, (100,100), (200,341), (0,0,255), 5)

cv2.imshow("cizgi", img)
cv2.waitKey()

#dirdörtgen
# (resim, başlangıç noktası, bitiş noktası, renk)
cv2.rectangle(img, (0,0), (256,256), (255,0,0), cv2.FILLED)
cv2.imshow("Dikdortgen", img)
cv2.waitKey()


#çember 
# (resim, merkez, yarıçap, renk)
cv2.circle(img,(300,300),45,(0,0,255))
cv2.imshow("cember", img)
cv2.waitKey()

#daire 
cv2.circle(img,(400,400),45,(0,0,255), cv2.FILLED)
cv2.imshow("dolu cember", img)
cv2.waitKey()


#metin
# (resim, ne yazacağı, başlangıç noktası, font, font kalınlıgı, renk)
cv2.putText(img, "goruntu isleme", (150,150), cv2.FONT_ITALIC, 1, (255,255,255))
cv2.imshow("metin", img)
cv2.waitKey()