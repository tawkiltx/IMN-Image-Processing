import cv2
import numpy as np

# 1. Lire une image A en couleur de format .JPG
image = cv2.imread('./Images/A.jpg') # Image Read

# 2. L'afficher sur l'écran.
cv2.imshow('Image originale', image)
cv2.waitKey(0) # Attente
cv2.destroyAllWindows()