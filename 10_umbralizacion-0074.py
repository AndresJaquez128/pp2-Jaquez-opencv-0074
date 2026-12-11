# Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana
import cv2

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")

imagen = cv2.imread("imagenes0074/santana0074.jpg")

if imagen is None:
    print("No se encontró la imagen")
else:
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    valor, binaria = cv2.threshold(gris, 127, 255, cv2.THRESH_BINARY)
    cv2.imshow("Escala de Grises - 0074", gris)
    cv2.imshow("Imagen Binaria Threshold - 0074", binaria)
    cv2.imwrite("resultados0074/santana_binaria-0074.jpg", binaria)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")