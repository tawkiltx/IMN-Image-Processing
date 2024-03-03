import cv2
import numpy as np
import matplotlib.pyplot as plt

# Charger l'image
image_trui = cv2.imread('./Images/trui.png', cv2.IMREAD_GRAYSCALE)

# Calculer la transformée de Fourier de l'image
fourier_transform = np.fft.fft2(image_trui)
# Centrer la transformée de Fourier
fourier_transform_shifted = np.fft.fftshift(fourier_transform)
# Calculer la partie réelle et imaginaire
magnitude_spectrum = np.abs(fourier_transform_shifted)
phase_spectrum = np.angle(fourier_transform_shifted)

# Afficher l'image module (magnitude)
plt.imshow(np.log(magnitude_spectrum + 1), cmap='gray')
plt.title('Image module de la transformée de Fourier')
plt.colorbar()
plt.savefig('./Images/trui_module_tf.png')
plt.show()

# Afficher l'image de l'argument (phase)
plt.imshow(phase_spectrum, cmap='gray')
plt.title("Image de l'argument de la transformée de Fourier")
plt.colorbar()
plt.savefig('./Images/trui_argument_tf.png')
plt.show()
