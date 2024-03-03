import cv2

# 1. Lire une image A en couleur de format .PNG.
image = cv2.imread('./Images/A.png')

# 9. Convertir A en binaire.
_, image_binaire = cv2.threshold(image, 127, 255, cv2.THRESH_BINARY)


# 11. Trouver l'image inverse de A. L'afficher
image_inverse = cv2.bitwise_not(image_binaire)
cv2.imwrite('./Images/A_inverse.png', image_inverse)