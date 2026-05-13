""" 
1 - Erozyon --> Toprak erozyonu gibidir. Ön plandaki nesnenin sınırlarını aşındırır.
2 - Genişleme --> Erozyonun tam tersidir. Ve aynı zamanda orjinal görüntüdeki beyaz bölgeyi artırır.
3 - Açma --> Erozyon + Genişleme
4 - Kapatma --> Açmanın tam tersi --> Genişleme + Erozyon
5 - Morfolojik Gradyanlar --> Genişleme - Erozyon
"""

import cv2
import matplotlib.pyplot as plt
import numpy as np

#resmi içe aktar
img = cv2.imread("images/11.jpg", 0)
plt.figure(), plt.imshow(img, cmap = "gray"), plt.axis("off"), plt.title("Orjinal Img"), plt.show()

# erozyon
kernel = np.ones((5,5), dtype = np.uint8) 
result = cv2.erode(img, kernel, iterations = 1)
plt.figure(), plt.imshow(result, cmap = "gray"), plt.axis("off"), plt.title("Erozyon"), plt.show()


#genişleme (dilation)
result2 = cv2.dilate(img, kernel, iterations = 1)
plt.figure(), plt.imshow(result2, cmap = "gray"), plt.axis("off"), plt.title("Genisleme"), plt.show()


#Açılma 
#white noise
whiteNoise = np.random.randint(0,2,size = img.shape[:2])
whiteNoise = whiteNoise * 255 
plt.figure(), plt.imshow(whiteNoise, cmap = "gray"), plt.axis("off"), plt.title("white Noise"), plt.show()

noise_img = whiteNoise + img
plt.figure(), plt.imshow(noise_img, cmap = "gray"), plt.axis("off"), plt.title("Image with white noise"), plt.show()

#Açılma
opening = cv2.morphologyEx(noise_img.astype(np.float32), cv2.MORPH_OPEN, kernel)
plt.figure(), plt.imshow(opening, cmap = "gray"), plt.axis("off"), plt.title("acilma"), plt.show()

#black noise
blacknoise = np.random.randint(0,2,size = img.shape[:2])
blacknoise = whiteNoise - 255
plt.figure(), plt.imshow(blacknoise, cmap = "gray"), plt.axis("off"), plt.title("black noise"), plt.show()


black_noise_img = blacknoise + img
black_noise_img[black_noise_img <= -245] = 0
plt.figure(), plt.imshow(black_noise_img, cmap = "gray"), plt.axis("off"), plt.title("black noise image"), plt.show()


#kapatma
closing = cv2.morphologyEx(black_noise_img.astype(np.float32), cv2.MORPH_CLOSE, kernel)
plt.figure(), plt.imshow(closing, cmap = "gray"), plt.axis("off"), plt.title("kapama"), plt.show()


#gradient 
gradient = cv2.morphologyEx(img, cv2.MORPH_GRADIENT, kernel)
plt.figure(), plt.imshow(gradient, cmap = "gray"), plt.axis("off"), plt.title("gradyan"), plt.show()