import cv2

# 1. Lire une image A en couleur de format .PNG.
image = cv2.imread('./Images/A.png') # Image Read


# 7. Afficher A en niveaux de rouge, niveaux du vert et en niveaux du bleu. Retrouver l’image d’origine.
image_rouge = image.copy()
image_rouge[:, :, 1] = 0  # Mise à zéro des canaux verts
image_rouge[:, :, 0] = 0  # Mise à zéro des canaux bleus
cv2.imwrite('./Images/A_rouge.png', image_rouge)
image_vert = image.copy()
image_vert[:, :, 0] = 0  # Mise à zéro des canaux rouges
image_vert[:, :, 2] = 0  # Mise à zéro des canaux bleus
cv2.imwrite('./Images/A_vert.png', image_vert)
image_bleu = image.copy()
image_bleu[:, :, 2] = 0  # Mise à zéro des canaux rouges
image_bleu[:, :, 1] = 0  # Mise à zéro des canaux verts
cv2.imwrite('./Images/A_bleu.png', image_bleu)