import cv2
import matplotlib.pyplot as plt 

img = cv2.imread("images/12.png", 0)

plt.figure(), plt.imshow(img, cmap = "gray"), plt.axis("off"), plt.title("orjinal image"), plt.show()

# X Gradyan
sobelx = cv2.Sobel(img, ddepth = cv2.CV_16S, dx = 1, dy = 0, ksize = 5)

plt.figure(), plt.imshow(sobelx, cmap = "gray"), plt.axis("off"), plt.title("sobelx Image"), plt.show()

# Y Gradyan
sobely = cv2.Sobel(img, ddepth = cv2.CV_16S, dx = 0, dy = 1, ksize = 5)
plt.figure(), plt.imshow(sobely, cmap = "gray"), plt.axis("off"), plt.title("sobely Image"), plt.show()

# Laplacian 
laplacian = cv2.Laplacian(img, ddepth = cv2.CV_16S)
plt.figure(), plt.imshow(laplacian, cmap = "gray"), plt.axis("off"), plt.title("Laplacian"), plt.show()