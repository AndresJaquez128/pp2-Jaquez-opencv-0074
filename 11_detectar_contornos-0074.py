# Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana
import cv2

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")

imagen = cv2.imread("imagenes0074/santana0074.jpg")

if imagen is None:
    print("No se encontró la imagen")
else:
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    _, binaria = cv2.threshold(gris, 127, 255, cv2.THRESH_BINARY)
    contornos, jerarquia = cv2.findContours(
        binaria,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )
    cv2.drawContours(imagen, contornos, -1, (0, 255, 0), 2)
    print("Contornos encontrados en Carlos Santana (0074):", len(contornos))
    cv2.imshow("Contornos Detectados - 0074", imagen)
    cv2.imwrite("resultados0074/santana_contornos-0074.jpg", imagen)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")