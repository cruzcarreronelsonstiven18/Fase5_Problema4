
# PROBLEMA 4 - VIDEOTECA DIGITAL

# Matriz con informacion de 7 peliculas
videoteca = [
    ["Avatar", 2009, 7.8, "Ciencia ficcion"],
    ["Titanic", 1997, 7.9, "Romance"],
    ["Interestelar", 2014, 8.7, "Ciencia ficcion"],
    ["Coco", 2017, 8.4, "Animacion"],
    ["Gladiador", 2000, 8.5, "Accion"],
    ["Encanto", 2021, 7.2, "Animacion"],
    ["Inception", 2010, 8.8, "Suspenso"]
]

# Funcion para contar peliculas segun calificacion y año
def contar_titulos(videoteca, calificacion_minima, anio_limite):
    contador = 0

    for pelicula in videoteca:
        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]
        genero = pelicula[3]

        if calificacion >= calificacion_minima and anio <= anio_limite:
            contador += 1
            print(titulo, "-", anio, "-", calificacion, "-", genero)

    return contador


# Programa principal
print("===== VIDEOTECA DIGITAL =====")

calificacion_minima = float(input("Ingrese la calificacion minima: "))
anio_limite = int(input("Ingrese el año limite: "))

total = contar_titulos(videoteca, calificacion_minima, anio_limite)

print("\nTotal de titulos que cumplen las condiciones:", total)
