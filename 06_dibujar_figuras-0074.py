# Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana
import cv2

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")

imagen = cv2.imread("imagenes0074/santana0074.jpg")

if imagen is None:
    print("No se encontró la imagen")
else:
    cv2.line(imagen, (50, 50), (300, 50), (255, 0, 0), 3)
    cv2.rectangle(imagen, (50, 100), (250, 250), (0, 255, 0), 3)
    cv2.circle(imagen, (400, 180), 70, (0, 0, 255), 3)

    cv2.imshow("Figuras Geometricas en Imagen - Jaquez 0074", imagen)
    cv2.imwrite("resultados0074/santana_figuras-0074.jpg", imagen)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")