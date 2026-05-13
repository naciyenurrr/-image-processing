#Ortalama Bulanıklaştırma(Mean Blur)
#Gauss Bulanıklaştırma(Gaussian Blur)
#Medyan Bulanıklaştırma(Median Blur)

import cv2
import matplotlib.pyplot as plt
import numpy as np
import warnings
warnings.filterwarnings("ignore")


#Blurring --> detayı azaltır, gürültüye engeller..
img = cv2.imread("images/10.jpg")
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
plt.figure()
plt.imshow(img)
plt.axis("off")
plt.title("Orjinal goruntu")


#Ortalama bulanıklaştırma
dst2 = cv2.blur(img, ksize = (3,3))
plt.figure(), plt.imshow(dst2), plt.axis("off"), plt.title("ortalama blur")

#gaussian blur --> Ağırlıklandırarak yapılır. 
gb = cv2.GaussianBlur(img, ksize = (3,3), sigmaX = 7)
plt.figure(), plt.imshow(gb), plt.axis("off"), plt.title("gauss blur")

#medyan blur
mb = cv2.medianBlur(img, ksize=3)
plt.figure(),plt.imshow(mb), plt.axis("off"), plt.title("median blur"), plt.show()

def gaussianNoise(image):
    row,col,ch = image.shape
    mean = 0
    var = 0.05
    sigma = var**0.5

    gauss = np.random.normal(mean,sigma, (row,col,ch))
    gauss = gauss.reshape(row,col,ch)
    noisy = image + gauss 

    return noisy

#içe aktar ve normalize et
img = cv2.imread("images/10.jpg")
img = cv2.cvtColor(img,cv2.COLOR_BGR2RGB) / 255
plt.figure()
plt.imshow(img)
plt.axis("off")
plt.title("orjinal goruntu")
plt.show()

gaussianNoisyImage = gaussianNoise(img)
plt.figure(), plt.imshow(gaussianNoisyImage), plt.axis("off"), plt.title("Gaussian Noise"), plt.show()


#gauss blur 
gb2 = cv2.GaussianBlur(gaussianNoisyImage, ksize = (3,3), sigmaX = 7)
plt.figure(), plt.imshow(gb2), plt.axis("off"), plt.title("less than gauss noisy"), plt.show()


def saltPepperNoise(image):
    row, col, ch = image.shape #resmi row, col, ve ch olmak üzere 3 e ayırdık.
    salt_vs_pepper = 0.5
    amount = 0.004
    noisy = np.copy(image) #orjinal görüntüyü ilerde lazım olabilir diye "noisy" değişkeninin içerisine kopyaladım..
    
    #salt --> beyaz noktacıkları ekliyorun
    num_salt = np.ceil(amount * image.size ** salt_vs_pepper)
    coords = [np.random.randint(0, i-1, int(num_salt)) for i in image.shape]
    noisy[coords[0], coords[1], coords[2]] = 1 #beyaz noktacıklar 1

    #pepper --> siyah
    num_pepper = np.ceil(amount * image.size * 1 - salt_vs_pepper)
    coords = [np.random.randint(0, i-1, int(num_pepper)) for i in image.shape]
    noisy[coords[0], coords[1], coords[2]] = 0 #siyah noktacıklar 0

    return noisy

spImage = saltPepperNoise(img)
plt.figure()
plt.imshow(spImage)
plt.axis("off")
plt.title("spImage")
plt.show()

mb2 = cv2.medianBlur(spImage.astype(np.float32), ksize = 3)
plt.figure(), plt.imshow(mb2), plt.axis("off"), plt.title("Using median blur"), plt.show()
