import cv2
import numpy as np

# 1. Lire une image A en couleur de format .PNG.
image = cv2.imread('./Images/A.png')

# 2. L'afficher sur l'écran.
cv2.imshow('Image originale', image)
cv2.waitKey(0)
cv2.destroyAllWindows()

# 3. Afficher ses dimensions.
dimensions = image.shape
print("Dimensions de l'image :", dimensions)

# 4. Sauvegarder l'image précédente sous format .JPG et .TIFF.
cv2.imwrite('./Images/A.jpg', image)
cv2.imwrite('./Images/A.tiff', image)

# 5. Afficher leurs dimensions.
image_jpg = cv2.imread('image.jpg')
image_tiff = cv2.imread('image.tiff')
print("Dimensions de l'image JPG :", image_jpg.shape)
print("Dimensions de l'image TIFF :", image_tiff.shape)


# 7. Afficher A en niveaux de rouge, niveaux du vert et en niveaux du bleu. Retrouver l’image d’origine.
rouge = image.copy()
rouge[:, :, 1] = 0  # Mise à zéro des canaux verts
rouge[:, :, 2] = 0  # Mise à zéro des canaux bleus
vert = image.copy()
vert[:, :, 0] = 0  # Mise à zéro des canaux rouges
vert[:, :, 2] = 0  # Mise à zéro des canaux bleus
bleu = image.copy()
bleu[:, :, 0] = 0  # Mise à zéro des canaux rouges
bleu[:, :, 1] = 0  # Mise à zéro des canaux verts

cv2.imshow('Rouge', rouge)
cv2.imshow('Vert', vert)
cv2.imshow('Bleu', bleu)
cv2.waitKey(0)
cv2.destroyAllWindows()

# 8. Convertir A en niveaux de gris.
image_gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imshow('Image en niveaux de gris', image_gris)
cv2.waitKey(0)
cv2.destroyAllWindows()

# 9. Convertir A en binaire.
_, image_binaire = cv2.threshold(image_gris, 127, 255, cv2.THRESH_BINARY)
cv2.imshow('Image binaire', image_binaire)
cv2.waitKey(0)
cv2.destroyAllWindows()

# 10. Tracer l'histogramme de A.
histogram = cv2.calcHist([image], [0], None, [256], [0, 256])
histogram = histogram.squeeze()
import matplotlib.pyplot as plt
plt.plot(histogram)
plt.title('Histogramme de l\'image')
plt.show()

# 11. Trouver l'image inverse de A. L'afficher
image_inverse = cv2.bitwise_not(image)
cv2.imshow('Image inverse', image_inverse)
cv2.waitKey(0)
cv2.destroyAllWindows()

# 12. Convertir l'image RVB en HSV. Afficher les composantes H,S et V.
image_hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
h, s, v = cv2.split(image_hsv)
cv2.imshow('Composante H', h)
cv2.imshow('Composante S', s)
cv2.imshow('Composante V', v)
cv2.waitKey(0)
cv2.destroyAllWindows()
