"""
Método Iterativo de Gauss-Seidel
---------------------------------
Resuelve un sistema de ecuaciones lineales Ax = b usando el
método iterativo de Gauss-Seidel. En cada iteración, cada
variable se actualiza inmediatamente con los valores más
recientes de las demás variables.

Converge cuando la matriz A es diagonalmente dominante o
definida positiva.
"""

ZERO_TOLERANCE = 1e-12


def ingresar_sistema():
    """Solicita al usuario la matriz A, el vector b y los parámetros de iteración."""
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

    print("\nIngrese la aproximación inicial x0")
    print(f"({n} valores separados por espacios, o presione Enter para usar ceros):")
    entrada = input("  x0 = ").strip()
    if entrada == "":
        x0 = [0.0] * n
    else:
        while True:
            try:
                x0 = list(map(float, entrada.split()))
                if len(x0) != n:
                    print(f"  Error: se esperaban {n} valores.")
                    entrada = input("  x0 = ").strip()
                    continue
                break
            except ValueError:
                print("  Error: ingrese solo números.")
                entrada = input("  x0 = ").strip()

    tolerancia = input("\nIngrese la tolerancia (p. ej. 1e-6) [default: 1e-6]: ").strip()
    tolerancia = float(tolerancia) if tolerancia else 1e-6

    max_iter = input("Ingrese el número máximo de iteraciones [default: 100]: ").strip()
    max_iter = int(max_iter) if max_iter else 100

    return n, A, b, x0, tolerancia, max_iter


def verificar_diagonal_dominante(n, A):
    """
    Verifica si la matriz A es diagonalmente dominante.
    Emite una advertencia si no lo es (el método puede no converger).
    """
    for i in range(n):
        suma_otros = sum(abs(A[i][j]) for j in range(n) if j != i)
        if abs(A[i][i]) < suma_otros:
            print(
                f"  Advertencia: la matriz NO es diagonalmente dominante en la fila {i+1}. "
                "El método puede no converger."
            )
            return False
    return True


def gauss_seidel(n, A, b, x0, tolerancia, max_iter):
    """
    Aplica el método iterativo de Gauss-Seidel.

    Parámetros
    ----------
    n        : número de ecuaciones
    A        : matriz de coeficientes (lista de listas)
    b        : vector de términos independientes
    x0       : vector de aproximación inicial
    tolerancia : criterio de parada (error relativo máximo)
    max_iter : número máximo de iteraciones

    Retorna (x, iteraciones) donde x es la solución aproximada
    o lanza ValueError si el método no converge.
    """
    x = list(x0)

    for it in range(1, max_iter + 1):
        x_anterior = list(x)

        for i in range(n):
            if abs(A[i][i]) < ZERO_TOLERANCE:
                raise ValueError(
                    f"El coeficiente diagonal A[{i+1}][{i+1}] es cero. "
                    "Reordene las ecuaciones para que los coeficientes diagonales sean no nulos."
                )
            suma = sum(A[i][j] * x[j] for j in range(n) if j != i)
            x[i] = (b[i] - suma) / A[i][i]

        # Error relativo máximo
        error = max(
            abs(x[i] - x_anterior[i]) / (abs(x[i]) if abs(x[i]) > ZERO_TOLERANCE else 1.0)
            for i in range(n)
        )

        print(f"  Iteración {it:3d}: x = [{', '.join(f'{xi:.6f}' for xi in x)}]  error = {error:.2e}")

        if error < tolerancia:
            return x, it

    raise ValueError(
        f"El método no convergió después de {max_iter} iteraciones. "
        "Verifique que la matriz sea diagonalmente dominante o aumente el número de iteraciones."
    )


def mostrar_solucion(x, iteraciones):
    """Imprime el vector solución y el número de iteraciones utilizadas."""
    print(f"\n--- Solución (convergió en {iteraciones} iteración(es)) ---")
    for i, xi in enumerate(x):
        print(f"  x{i+1} = {xi:.6f}")


def ejecutar():
    """Punto de entrada del método."""
    print("\n========================================")
    print(" Método Iterativo de Gauss-Seidel")
    print("========================================")
    n, A, b, x0, tolerancia, max_iter = ingresar_sistema()

    verificar_diagonal_dominante(n, A)

    print(f"\n  Tolerancia: {tolerancia}  |  Máximo de iteraciones: {max_iter}\n")
    try:
        x, iteraciones = gauss_seidel(n, A, b, x0, tolerancia, max_iter)
        mostrar_solucion(x, iteraciones)
    except ValueError as e:
        print(f"  Error: {e}")


if __name__ == "__main__":
    ejecutar()
