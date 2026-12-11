# Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana
import cv2

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")

imagen = cv2.imread("imagenes0074/santana0074.jpg")

if imagen is None:
    print("No se encontró la imagen")
else:
    alto, ancho = imagen.shape[:2]
    centro = (ancho // 2, alto // 2)
    matriz = cv2.getRotationMatrix2D(centro, 45, 1.0)
    rotada = cv2.warpAffine(imagen, matriz, (ancho, alto))

    cv2.imshow("Original - 0074", imagen)
    cv2.imshow("Rotada 45 Grados - 0074", rotada)
    cv2.imwrite("resultados0074/santana_rotada-0074.jpg", rotada)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")