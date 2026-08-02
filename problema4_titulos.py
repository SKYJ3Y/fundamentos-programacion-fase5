#---------------------------------------------------------------
# Curso: Fundamentos de Programación
# Código del curso: 213022
# Fase 5 - Evaluación Final POA
# Problema 4
#
# Estudiante: Jeins Grendy López Mestizo
# Grupo: 14
# ---------------------------------------------------------------

# Matriz con la información de los títulos
titulos = [
    ["Interestelar", 2014, 9, "Ciencia ficción"],
    ["Coco", 2017, 8, "Animación"],
    ["Avengers: Endgame", 2019, 9, "Acción"],
    ["Joker", 2019, 8, "Drama"],
    ["Titanic", 1997, 9, "Romance"],
    ["The Batman", 2022, 8, "Acción"],
    ["Dune", 2021, 9, "Ciencia ficción"]
]

# Criterios de evaluación
calificacion_minima = 8
anio_limite = 2014

# Función para contar los títulos que cumplen los criterios
def contar_titulos(matriz, calificacion, anio):
    contador = 0

    for titulo in matriz:
        if titulo[2] >= calificacion and titulo[1] >= anio:
            contador += 1

    return contador

# Llamado de la función
total = contar_titulos(titulos, calificacion_minima, anio_limite)

# Mostrar el resultado
print("Cantidad de títulos que cumplen los criterios:", total)