matriz = [
    [1, 2, 3],      # Ciudad 1
    [4, 5, 6],      # Ciudad 2
    [7, 8, 9],      # Ciudad 3
    [10, 11, 12]    # Ciudad 4
]

# Inicializar la variable de suma
suma = 0

# Iterar a través de filas y columnas para sumar elementos
for fila in matriz:
    for elemento in fila:
        suma += elemento

# Mostrar el resultado de la suma
print("La suma de todos los elementos de la matrizes:",suma)