import cv2
import numpy as np

# 1. Lire une image A en couleur de format .PNG.
image = cv2.imread('./Images/A.png')

# 3. Afficher ses dimensions.
dimensions = image.shape
print("Dimensions de l'image :", dimensions)