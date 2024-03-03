import cv2
import numpy as np
import matplotlib.pyplot as plt

# Charger les images
image_cameraman = cv2.imread('./Images/cameraman.jpg', cv2.IMREAD_GRAYSCALE)
image_trui = cv2.imread('./Images/trui.png', cv2.IMREAD_GRAYSCALE)

# Calculer la transformée de Fourier de l'image cameraman pour obtenir le module
fourier_cameraman = np.fft.fft2(image_cameraman)
magnitude_spectrum_cameraman = np.abs(fourier_cameraman)

# Calculer la transformée de Fourier de l'image trui pour obtenir l'argument
fourier_trui = np.fft.fft2(image_trui)
phase_spectrum_trui = np.angle(fourier_trui)

# Construire une image avec le module de cameraman et l'argument de trui
combined_spectrum = magnitude_spectrum_cameraman * np.exp(1j * phase_spectrum_trui)
# Appliquer la transformée de Fourier inverse pour obtenir l'image finale
final_image = np.fft.ifft2(combined_spectrum)
final_image = np.abs(final_image).astype(np.uint8)  # Convertir en entiers non signés

# Afficher l'image finale
plt.imshow(final_image, cmap='gray')
plt.title('Image finale')
plt.axis('off')
plt.savefig('./Images/8_construite.png')
plt.show()
