matrix_3d = [
    [   # Ciudad 1
        [1, 2, 3],   # Semana 1
        [4, 5, 6]    # Semana 2
    ],
    [   # Ciudad 2
        [7, 8, 9],
        [10, 11, 12]
    ],
    [   # Ciudad 3
        [13, 14, 15],
        [16, 17, 18]
    ],
    [   # Ciudad 4
        [19, 20, 21],
        [22, 23, 24]
    ]
]

print("Exploración de una matriz 3D (4 ciudades):")
for city_index, city in enumerate(matrix_3d):
    print(f"\nCiudad {city_index+1}:")
    for week_index, week in enumerate(city):
        print(f"  Semana {week_index+1}: ", end="")
        for day in week:
            print(day, end=" ")

