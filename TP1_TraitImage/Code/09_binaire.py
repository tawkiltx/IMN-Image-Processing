import cv2

# 1. Lire une image A en couleur de format .PNG.
image = cv2.imread('./Images/A.png')

# 8. Convertir A en niveaux de gris.
image_gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 9. Convertir A en binaire.
_, image_binaire = cv2.threshold(image_gris, 127, 255, cv2.THRESH_BINARY)
cv2.imwrite('./Images/A_Binaire.png', image_binaire)