"""
Eliminación Gaussiana con Sustitución Hacia Atrás
--------------------------------------------------
Resuelve un sistema de ecuaciones lineales Ax = b usando
eliminación hacia adelante para obtener una matriz triangular
superior, seguida de sustitución hacia atrás para encontrar x.
"""

import copy

ZERO_TOLERANCE = 1e-12


def ingresar_sistema():
    """Solicita al usuario la matriz aumentada [A|b]."""
    n = int(input("Ingrese el número de ecuaciones (n): "))
    print(f"Ingrese la matriz aumentada [{n}x{n+1}] fila por fila")
    print("(coeficientes seguidos del término independiente separados por espacios):")
    A = []
    for i in range(n):
        while True:
            try:
                fila = list(map(float, input(f"  Fila {i+1}: ").split()))
                if len(fila) != n + 1:
                    print(f"  Error: se esperaban {n+1} valores. Intente de nuevo.")
                    continue
                A.append(fila)
                break
            except ValueError:
                print("  Error: ingrese solo números. Intente de nuevo.")
    return n, A


def eliminacion_gaussiana(n, A):
    """
    Realiza la eliminación gaussiana sobre la matriz aumentada A (modificada en-lugar).

    Retorna True si el proceso es exitoso, False si el sistema es singular.
    """
    for k in range(n - 1):
        # Verificar que el pivote no sea cero
        if abs(A[k][k]) < ZERO_TOLERANCE:
            print(f"  Error: el pivote en la fila {k+1} es cero o casi cero.")
            print("  El sistema puede ser singular. Considere usar pivoteo parcial.")
            return False
        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            for j in range(k, n + 1):
                A[i][j] -= factor * A[k][j]
    return True


def sustitucion_hacia_atras(n, A):
    """
    Realiza sustitución hacia atrás sobre la matriz triangular superior A.

    Retorna el vector solución x.
    """
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        if abs(A[i][i]) < ZERO_TOLERANCE:
            raise ValueError(f"División por cero en la fila {i+1}: sistema singular.")
        x[i] = A[i][n]
        for j in range(i + 1, n):
            x[i] -= A[i][j] * x[j]
        x[i] /= A[i][i]
    return x


def mostrar_solucion(x):
    """Imprime el vector solución."""
    print("\n--- Solución ---")
    for i, xi in enumerate(x):
        print(f"  x{i+1} = {xi:.6f}")


def ejecutar():
    """Punto de entrada del método."""
    print("\n========================================")
    print(" Eliminación Gaussiana con Sustitución Hacia Atrás")
    print("========================================")
    n, A = ingresar_sistema()
    A_copia = copy.deepcopy(A)

    exito = eliminacion_gaussiana(n, A_copia)
    if not exito:
        return

    try:
        x = sustitucion_hacia_atras(n, A_copia)
        mostrar_solucion(x)
    except ValueError as e:
        print(f"  Error: {e}")


if __name__ == "__main__":
    ejecutar()
