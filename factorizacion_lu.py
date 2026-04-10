"""
Factorización LU
----------------
Resuelve un sistema de ecuaciones lineales Ax = b usando
descomposición LU (Doolittle): A = L * U, donde L es triangular
inferior con unos en la diagonal y U es triangular superior.
Se resuelve primero Ly = b (sustitución hacia adelante) y
luego Ux = y (sustitución hacia atrás).
"""

import copy

ZERO_TOLERANCE = 1e-12


def ingresar_sistema():
    """Solicita al usuario la matriz A y el vector b."""
    n = int(input("Ingrese el número de ecuaciones (n): "))
    print(f"Ingrese la matriz de coeficientes A [{n}x{n}] fila por fila")
    print("(valores separados por espacios):")
    A = []
    for i in range(n):
        while True:
            try:
                fila = list(map(float, input(f"  Fila {i+1}: ").split()))
                if len(fila) != n:
                    print(f"  Error: se esperaban {n} valores. Intente de nuevo.")
                    continue
                A.append(fila)
                break
            except ValueError:
                print("  Error: ingrese solo números. Intente de nuevo.")

    print(f"\nIngrese el vector de términos independientes b ({n} valores separados por espacios):")
    while True:
        try:
            b = list(map(float, input("  b = ").split()))
            if len(b) != n:
                print(f"  Error: se esperaban {n} valores. Intente de nuevo.")
                continue
            break
        except ValueError:
            print("  Error: ingrese solo números. Intente de nuevo.")

    return n, A, b


def factorizacion_lu(n, A):
    """
    Descompone la matriz A en L y U usando el método de Doolittle.

    Retorna (L, U) o lanza ValueError si la matriz es singular.
    """
    L = [[0.0] * n for _ in range(n)]
    U = [[0.0] * n for _ in range(n)]

    for i in range(n):
        L[i][i] = 1.0  # Diagonal de L es 1 (Doolittle)

        # Calcular fila i de U
        for j in range(i, n):
            suma = sum(L[i][k] * U[k][j] for k in range(i))
            U[i][j] = A[i][j] - suma

        # Verificar pivote
        if abs(U[i][i]) < ZERO_TOLERANCE:
            raise ValueError(
                f"Pivote cero o casi cero en U[{i+1}][{i+1}]. "
                "La matriz puede ser singular o requerir pivoteo."
            )

        # Calcular columna i de L
        for j in range(i + 1, n):
            suma = sum(L[j][k] * U[k][i] for k in range(i))
            L[j][i] = (A[j][i] - suma) / U[i][i]

    return L, U


def sustitucion_hacia_adelante(n, L, b):
    """
    Resuelve Ly = b usando sustitución hacia adelante.

    Retorna el vector y.
    """
    y = [0.0] * n
    for i in range(n):
        y[i] = b[i] - sum(L[i][j] * y[j] for j in range(i))
        # L[i][i] = 1 (Doolittle), no se divide
    return y


def sustitucion_hacia_atras(n, U, y):
    """
    Resuelve Ux = y usando sustitución hacia atrás.

    Retorna el vector x.
    """
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        if abs(U[i][i]) < ZERO_TOLERANCE:
            raise ValueError(f"División por cero en U[{i+1}][{i+1}]: sistema singular.")
        x[i] = (y[i] - sum(U[i][j] * x[j] for j in range(i + 1, n))) / U[i][i]
    return x


def mostrar_matrices(L, U):
    """Muestra las matrices L y U factorizadas."""
    n = len(L)
    print("\n--- Matriz L (triangular inferior) ---")
    for fila in L:
        print("  " + "  ".join(f"{v:10.6f}" for v in fila))
    print("\n--- Matriz U (triangular superior) ---")
    for fila in U:
        print("  " + "  ".join(f"{v:10.6f}" for v in fila))


def mostrar_solucion(x):
    """Imprime el vector solución."""
    print("\n--- Solución ---")
    for i, xi in enumerate(x):
        print(f"  x{i+1} = {xi:.6f}")


def ejecutar():
    """Punto de entrada del método."""
    print("\n========================================")
    print(" Factorización LU (Doolittle)")
    print("========================================")
    n, A, b = ingresar_sistema()

    try:
        L, U = factorizacion_lu(n, A)
        mostrar_matrices(L, U)

        y = sustitucion_hacia_adelante(n, L, b)
        x = sustitucion_hacia_atras(n, U, y)
        mostrar_solucion(x)
    except ValueError as e:
        print(f"  Error: {e}")


if __name__ == "__main__":
    ejecutar()
