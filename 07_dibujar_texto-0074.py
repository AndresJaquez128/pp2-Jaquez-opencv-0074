# Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana
import cv2

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")

imagen = cv2.imread("imagenes0074/santana0074.jpg")

if imagen is None:
    print("No se encontró la imagen")
else:
    cv2.putText(
        imagen,
        "Carlos Santana - NC 0074",
        (20, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )
    cv2.imshow("Imagen con Texto - 0074", imagen)
    cv2.imwrite("resultados0074/santana_texto-0074.jpg", imagen)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")