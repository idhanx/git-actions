import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
image_path="images/Sample_CV.jpg"
img=cv2.imread(image_path)
rgb=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
plt.figure(figsize=(12,5))
plt.subplot(1,2,1)
plt.title("Original Image (RGB)")
plt.imshow(rgb)
plt.axis("off")
plt.subplot(1,2,2)
plt.title("Original Image (Gray)")
plt.imshow(gray,cmap="gray")
plt.axis("off")
plt.tight_layout()
plt.show()