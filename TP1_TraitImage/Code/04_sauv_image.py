import cv2

# 1. Lire une image A en couleur de format .PNG.
image = cv2.imread('./Images/A.png')

# 4. Sauvegarder l'image précédente sous format .JPG et .TIFF.
cv2.imwrite('./Images/A.jpg', image)
cv2.imwrite('./Images/A.tiff', image)