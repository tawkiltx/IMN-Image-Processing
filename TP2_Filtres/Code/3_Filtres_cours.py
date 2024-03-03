import cv2

# Charger l'image avec bruit de poivre et sel
image_pepper_salt = cv2.imread('./Images/A_bruit_poivre_sel.jpg')

# Appliquer un filtre médian pour réduire le bruit de poivre et sel
median_filtered_image = cv2.medianBlur(image_pepper_salt, 5)

# Sauvegarder l'image filtrée avec le filtre médian
cv2.imwrite('./Images/A_salt_median.jpg', median_filtered_image)

# Charger l'image avec bruit de poivre et sel
image_gauss = cv2.imread('./Images/A_gaussien.jpg')

# Appliquer un filtre médian pour réduire le bruit de poivre et sel
median_filtered_image = cv2.medianBlur(image_gauss, 5)

# Sauvegarder l'image filtrée avec le filtre médian
cv2.imwrite('./Images/A_gauss_median.jpg', median_filtered_image)


# Charger l'image avec bruit gaussien
image_gaussian_noise = cv2.imread('./Images/A_gaussien.jpg')

# Appliquer un filtre passe-bas (flou gaussien) pour réduire le bruit gaussien
blurred_image = cv2.GaussianBlur(image_gaussian_noise, (5, 5), 0)

# Sauvegarde l'image filtrée avec le filtre passe-bas
cv2.imwrite('./Images/A_gauss_filtre_pb.jpg', blurred_image)

# Charger l'image avec bruit de poivre et sel
image_poivre_sel = cv2.imread('./Images/A_bruit_poivre_sel.jpg')

# Appliquer un filtre moyenneur (filtre passe-bas) pour réduire le bruit de poivre et sel
blurred_image = cv2.blur(image_poivre_sel, (5, 5))  # Vous pouvez ajuster la taille du noyau selon vos besoins

# Sauvegarde de l'image filtrée
cv2.imwrite('./Images/A_poivre_sel_filtre_pb.jpg', blurred_image)
