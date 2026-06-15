laberinto = [
    ["F", 1, 1, 1, 0, 1, 1, 1, 1],
    [-2, 0, 0, -1, 0, 1, 0, 1, 0],
    [1, 1, 0, 1, 1, 1, 0, 1, 0],
    [0, 1, 0, -1, 0, 0, 0, -1, 0],
    [1, 1, 1, 1, 1, 1, 1, 1, 0],
    [-1, 0, 0, 0, 0, 0, 0, 1, 1],
    [1, 1, 1, 1, -1, 1, 1, 1, 0],
    [1, 0, 0, 1, 0, 1, 0, 1, 0],
    ["I", 1, -1, 1, 1, 1, 0, 1, 1]
]

solucion = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0]
]


def mostrar_matriz(matriz):
    for i in range(9):
        for j in range(9):
            print(str(matriz[i][j]).rjust(3), end=" ")
        print()


def es_valido(fila, columna):
    if fila < 0 or fila >= 9:
        return False
    if columna < 0 or columna >= 9:
        return False
    if laberinto[fila][columna] == 0:
        return False
    if solucion[fila][columna] == 1:
        return False
    return True


def costo_vida(valor):
    if valor == -1:
        return 1
    elif valor == -2:
        return 2
    else:
        return 0


def resolver(fila, columna, vidas):
    if es_valido(fila, columna) == False:
        return False

    valor = laberinto[fila][columna]
    vidas = vidas - costo_vida(valor)

    if vidas <= 0:
        return False

    solucion[fila][columna] = 1

    print("\n" + "=" * 45)
    print("AVANCE DEL RATON")
    print("Fila:", fila + 1, "Columna:", columna + 1, "Vidas:", vidas)
    print("Matriz de recorrido:")
    mostrar_matriz(solucion)

    if laberinto[fila][columna] == "F":
        return True

    # Orden obligatorio: abajo, derecha, arriba e izquierda
    if resolver(fila + 1, columna, vidas):
        return True

    if resolver(fila, columna + 1, vidas):
        return True

    if resolver(fila - 1, columna, vidas):
        return True

    if resolver(fila, columna - 1, vidas):
        return True

    solucion[fila][columna] = 0

    print("\n" + "-" * 45)
    print("RETROCESO")
    print("Desde fila:", fila + 1, "Columna:", columna + 1)
    print("Matriz actual:")
    mostrar_matriz(solucion)

    return False


print("LABERINTO ORIGINAL")
mostrar_matriz(laberinto)

print("\nBUSCANDO SALIDA...")

if resolver(8, 0, 3):
    print("\n" + "=" * 45)
    print("RESULTADO FINAL")
    print("SI SE LOGRO LLEGAR A LA SALIDA")
    print("MATRIZ SOLUCION")
    mostrar_matriz(solucion)
else:
    print("\n" + "=" * 45)
    print("RESULTADO FINAL")
    print("NO SE LOGRO LLEGAR A LA SALIDA")
    print("MATRIZ FINAL")
    mostrar_matriz(solucion)