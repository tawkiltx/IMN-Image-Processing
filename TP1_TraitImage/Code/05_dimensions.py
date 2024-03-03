import cv2
import numpy as np

# 1. Lire une image A en couleur de format .PNG.
image_png = cv2.imread('./Images/A.png')
image_jpg = cv2.imread('./Images/A.jpg')
image_tiff = cv2.imread('./Images/A.tiff')


# 5. Afficher ses dimensions.
print("Dimansions --------------------------------- H, L, Nb C")
print("Dimensions de l'image PNG :", image_png.shape)
print("Dimensions de l'image JPG :", image_jpg.shape)
print("Dimensions de l'image TIFF :", image_tiff.shape)

# 5. Comparer.
