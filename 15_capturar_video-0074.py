# Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana
import cv2

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")

camara = cv2.VideoCapture(0)

if not camara.isOpened():
    print("No se pudo abrir la cámara")
else:
    print("Presiona ESC para salir")
    while True:
        correcto, fotograma = camara.read()
        if not correcto:
            print("No se pudo obtener el fotograma")
            break
        cv2.imshow("Camara en Tiempo Real - Jaquez 0074", fotograma)
        if cv2.waitKey(1) & 0xFF == 27:
            break

camara.release()
cv2.destroyAllWindows()

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")