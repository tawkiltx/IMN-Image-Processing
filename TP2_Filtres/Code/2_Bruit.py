import cv2
import numpy as np

# Charger l'image
image = cv2.imread('./Images/A.jpg')

# Paramètres du bruit de poivre et sel
amount = 0.05  # Pourcentage de pixels à bruités (peut être ajusté)
salt_value = [255, 255, 255]  # Valeur pour le bruit de poivre (blanc)
pepper_value = [0, 0, 0]      # Valeur pour le bruit de sel (noir)

# Générer un masque de bruit aléatoire
noise = np.random.rand(*image.shape[:2])
salt_coordinates = noise > (1 - amount)
pepper_coordinates = noise < amount

# Appliquer le bruit de poivre et sel à l'image
image[salt_coordinates] = salt_value
image[pepper_coordinates] = pepper_value

# Sauvegarde de l'image avec bruit de poivre et sel
cv2.imwrite('./Images/A_bruit_poivre_sel.jpg', image)

# Charger l'image
image = cv2.imread('./Images/A.jpg')

# Paramètres du bruit gaussien
mean = 0
stddev = 25

# Générer le bruit gaussien pour chaque canal de couleur
rows, cols, channels = image.shape
gaussian_noise = np.random.normal(mean, stddev, (rows, cols, channels)).astype(np.uint8)

# Ajouter le bruit gaussien à chaque canal de couleur de l'image
noisy_image = cv2.add(image, gaussian_noise)

# Sauvegarde de l'image avec bruit gaussien
cv2.imwrite('./Images/A_gaussien.jpg', noisy_image)
