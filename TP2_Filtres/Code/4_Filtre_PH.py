import cv2
import numpy as np

# Charger l'image
image = cv2.imread('./Images/A.jpg')

# Convertir l'image en niveaux de gris
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Sans utilisation d'un filtre moyenneur
laplacian_image_no_blur = cv2.Laplacian(gray_image, cv2.CV_64F)
laplacian_image_no_blur = np.uint8(np.absolute(laplacian_image_no_blur))

# Avec utilisation d'un filtre moyenneur (flou gaussien)
blurred_image = cv2.GaussianBlur(gray_image, (5, 5), 0)
laplacian_image_with_blur = cv2.Laplacian(blurred_image, cv2.CV_64F)
laplacian_image_with_blur = np.uint8(np.absolute(laplacian_image_with_blur))

# Afficher les images filtrées
cv2.imshow('Image avec filtre passe-haut (Sans moyenne)', laplacian_image_no_blur)
cv2.imshow('Image avec filtre passe-haut (Avec moyenne)', laplacian_image_with_blur)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Sauvegarde des images filtrées
cv2.imwrite('./Images/A_filtre_passe_haut_no_blur.jpg', laplacian_image_no_blur)
cv2.imwrite('./Images/A_filtre_passe_haut_with_blur.jpg', laplacian_image_with_blur)
