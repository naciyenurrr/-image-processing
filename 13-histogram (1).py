import cv2
import matplotlib.pyplot as plt 
import numpy as np 
"""
img = cv2.imread("images/13.png")
img_vis = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
plt.figure(), plt.imshow(img_vis), plt.show()

print(img.shape)
print(1536*1024*3)

img_hist = cv2.calcHist([img], channels = [0], mask = None, histSize = [256], ranges = [0,256])

print(img_hist.shape)

plt.figure(), plt.plot(img_hist), plt.show()


color = ("blue", "green", "red")
plt.figure()
for i, c in enumerate(color):
    hist = cv2.calcHist([img], channels = [i], mask = None, histSize = [256], ranges = [0,256])
    plt.plot(hist, color = c), plt.show()

print(1536*1024)
"""

golden_gate = cv2.imread("images/14.jpg")
golden_gate_vis = cv2.cvtColor(golden_gate, cv2.COLOR_BGR2RGB)
plt.figure(), plt.imshow(golden_gate_vis), plt.show()

print(golden_gate.shape)
print(1920*2560*3)

mask = np.zeros(golden_gate.shape[:2], np.uint8)

plt.figure(), plt.imshow(mask, cmap = "gray"), plt.show()

mask[1000:1500, 500:1000] = 255
plt.figure(), plt.imshow(mask, cmap = "gray"), plt.show()

masked_img_vis = cv2.bitwise_and(golden_gate_vis, golden_gate_vis, mask = mask)
plt.figure(), plt.imshow(masked_img_vis, cmap = "gray"), plt.show()

masked_img = cv2.bitwise_and(golden_gate, golden_gate, mask = mask)
masked_img_hist = cv2.calcHist([golden_gate], channels = [1], mask = mask, histSize = [256], ranges = [0,256])
plt.figure(), plt.plot(masked_img_hist), plt.show() 