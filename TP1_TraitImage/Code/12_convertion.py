import cv2

# 1. Lire une image A en couleur de format .PNG.
image = cv2.imread('./Images/A.png')

# 12. Convertir l'image RVB en HSV.
image_hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
h, s, v = cv2.split(image_hsv)

# Sauvegarder les composantes H, S et V en tant qu'images
cv2.imwrite('./Images/Teinte.png', h)
cv2.imwrite('./Images/Saturation.png', s)
cv2.imwrite('./Images/Valeur.png', v)