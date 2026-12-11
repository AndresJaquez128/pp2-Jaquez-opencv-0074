# Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana
import cv2
import numpy as np

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")

imagen = cv2.imread("imagenes0074/santana0074.jpg")

if imagen is None:
    print("No se encontró la imagen")
else:
    hsv = cv2.cvtColor(imagen, cv2.COLOR_BGR2HSV)
    inferior = np.array([35, 50, 50])
    superior = np.array([85, 255, 255])
    mascara = cv2.inRange(hsv, inferior, superior)
    resultado = cv2.bitwise_and(imagen, imagen, mask=mascara)

    cv2.imshow("Original - 0074", imagen)
    cv2.imshow("Mascara Verde - 0074", mascara)
    cv2.imshow("Color Detectado - 0074", resultado)
    cv2.imwrite("resultados0074/santana_color-0074.jpg", resultado)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")