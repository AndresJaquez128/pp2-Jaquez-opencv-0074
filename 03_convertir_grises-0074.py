# Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana
import cv2

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")

imagen = cv2.imread("imagenes0074/santana0074.jpg")

if imagen is None:
    print("No se encontró la imagen")
else:
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    cv2.imshow("Carlos Santana Original - 0074", imagen)
    cv2.imshow("Carlos Santana Escala de Grises - 0074", gris)
    cv2.imwrite("resultados0074/santana_gris-0074.jpg", gris)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")