import cv2

# 1. Lire une image A en couleur de format .PNG.
image = cv2.imread('./Images/A.png')

# 8. Convertir A en niveaux de gris.
image_gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imwrite('./Images/A_Gris.png', image_gris)