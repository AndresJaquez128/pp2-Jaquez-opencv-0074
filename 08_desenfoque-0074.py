# Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana
import cv2

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")

imagen = cv2.imread("imagenes0074/santana0074.jpg")

if imagen is None:
    print("No se encontró la imagen")
else:
    desenfocada = cv2.GaussianBlur(imagen, (15, 15), 0)
    cv2.imshow("Original - 0074", imagen)
    cv2.imshow("Desenfocada GaussianBlur - 0074", desenfocada)
    cv2.imwrite("resultados0074/santana_desenfocada-0074.jpg", desenfocada)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")