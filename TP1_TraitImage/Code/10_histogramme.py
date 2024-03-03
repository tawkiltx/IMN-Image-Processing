import cv2

# 1. Lire une image A en couleur de format .PNG.
image = cv2.imread('./Images/A.png')


# 10. Tracer l'histogramme de A.
histogram = cv2.calcHist([image], [0], None, [256], [0, 256])
histogram = histogram.squeeze()
import matplotlib.pyplot as plt
plt.plot(histogram)
plt.title('Histogramme de l\'image')
plt.savefig('./Images/Histogramme.png')