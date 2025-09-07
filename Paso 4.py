matriz_3d = [
    [   # Ciudad 1
        [11, 12, 13],
        [14, 15, 16]
    ],
    [   # Ciudad 2
        [21, 22, 23],
        [24, 25, 26]
    ],
    [   # Ciudad 3
        [31, 32, 33],
        [34, 35, 36]
    ],
    [   # Ciudad 4
        [41, 42, 43],
        [44, 45, 46]
    ]
]

# Inicializar la variable "maximo" con el valor mínimo posible
maximo = float('-inf')

# Iterar a través de ciudades, semanas y días para encontrar el elemento máximo
for ciudad in matriz_3d:
    for semana in ciudad:
        for dia in semana:
            if dia > maximo:
                maximo = dia

# Mostrar el resultado del elemento máximo
print("El elemento máximo en la matriz 3D")