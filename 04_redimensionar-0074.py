# Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana
import cv2

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")

imagen = cv2.imread("imagenes0074/santana0074.jpg")

if imagen is None:
    print("No se encontró la imagen")
else:
    nueva = cv2.resize(imagen, (400, 300))
    cv2.imshow("Original - 0074", imagen)
    cv2.imshow("Redimensionada 400x300 - 0074", nueva)
    cv2.imwrite("resultados0074/santana_redimensionada-0074.jpg", nueva)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")