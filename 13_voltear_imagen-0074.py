# Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana
import cv2

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")

imagen = cv2.imread("imagenes0074/santana0074.jpg")

if imagen is None:
    print("No se encontró la imagen")
else:
    horizontal = cv2.flip(imagen, 1)
    vertical = cv2.flip(imagen, 0)

    cv2.imshow("Original - 0074", imagen)
    cv2.imshow("Volteada Horizontal - 0074", horizontal)
    cv2.imshow("Volteada Vertical - 0074", vertical)

    cv2.imwrite("resultados0074/santana_horizontal-0074.jpg", horizontal)
    cv2.imwrite("resultados0074/santana_vertical-0074.jpg", vertical)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")