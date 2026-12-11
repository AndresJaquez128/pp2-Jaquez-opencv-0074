# Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana
import cv2

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")

ruta = "imagenes0074/santana0074.jpg"
imagen = cv2.imread(ruta)

if imagen is None:
    print("Error: no se encontró la imagen santana0074.jpg")
else:
    print("Imagen de Carlos Santana cargada correctamente (0074)")
    print("Tamaño de la imagen (Alto, Ancho, Canales):", imagen.shape)

print("Jaquez Andres NC = 0074 | Personaje: 30. Carlos Santana")