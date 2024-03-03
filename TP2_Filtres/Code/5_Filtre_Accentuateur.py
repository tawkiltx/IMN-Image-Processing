import cv2
import numpy as np

# Charger l'image
image = cv2.imread('./Images/A.jpg')

# Convertir l'image en niveaux de gris
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Définir un noyau de filtre accentuateur
kernel = np.array([[-1, -1, -1],
                   [-1,  9, -1],
                   [-1, -1, -1]])

# Appliquer le filtre accentuateur à l'image
accentuated_image = cv2.filter2D(gray_image, -1, kernel)

# Afficher l'image filtrée
cv2.imshow('Image avec filtre accentuateur', accentuated_image)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Sauvegarde de l'image filtrée
cv2.imwrite('./Images/A_filtre_accentuateur.jpg', accentuated_image)
