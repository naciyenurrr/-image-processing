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
