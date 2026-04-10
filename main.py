"""
Menú Principal - Sistemas de Ecuaciones Lineales
-------------------------------------------------
Seleccione el método numérico a utilizar para resolver
sistemas de la forma Ax = b.

Métodos disponibles:
  1. Eliminación Gaussiana con Sustitución Hacia Atrás
  2. Eliminación Gaussiana con Pivoteo Parcial
  3. Factorización LU (Doolittle)
  4. Método Iterativo de Gauss-Seidel
"""

import gauss_eliminacion
import gauss_pivoteo
import factorizacion_lu
import gauss_seidel

METODOS = {
    "1": ("Eliminación Gaussiana con Sustitución Hacia Atrás", gauss_eliminacion.ejecutar),
    "2": ("Eliminación Gaussiana con Pivoteo Parcial", gauss_pivoteo.ejecutar),
    "3": ("Factorización LU (Doolittle)", factorizacion_lu.ejecutar),
    "4": ("Método Iterativo de Gauss-Seidel", gauss_seidel.ejecutar),
}


def mostrar_menu():
    """Muestra las opciones disponibles en pantalla."""
    print("\n" + "=" * 50)
    print("   RESOLUCIÓN DE SISTEMAS DE ECUACIONES LINEALES")
    print("=" * 50)
    for clave, (nombre, _) in METODOS.items():
        print(f"  {clave}. {nombre}")
    print("  0. Salir")
    print("=" * 50)


def main():
    """Bucle principal del menú."""
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "0":
            print("\nSaliendo del programa. ¡Hasta luego!")
            break
        elif opcion in METODOS:
            nombre, funcion = METODOS[opcion]
            try:
                funcion()
            except KeyboardInterrupt:
                print("\n  Operación cancelada por el usuario.")
            except Exception as e:
                print(f"\n  Error inesperado: {e}")

            input("\nPresione Enter para volver al menú...")
        else:
            print("  Opción no válida. Por favor, elija entre 0 y 4.")


if __name__ == "__main__":
    main()
