"""
Interfaz por consola (menú) para interactuar con el controlador.
"""
from controlador import operaciones

def mostrar_menu() -> None:
    while True:
        print("\n--- GESTOR DE LIBROS (ORM) ---")
        print("1. Agregar libro")
        print("2. Listar todos")
        print("3. Buscar por categoría")
        print("4. Actualizar precio por título")
        print("5. Eliminar por título")
        print("6. Listar categorías")
        print("7. Crear categoría")
        print("8. Eliminar categoría")
        print("9. Salir")

        op = input("Seleccione una opción: ")

        if op == "1":
            t = input("Título: ")
            a = input("Autor: ")
            try:
                p = float(input("Precio: "))
            except ValueError:
                print("Precio inválido. Intente de nuevo.")
                continue
            cat = input("Categoría: ")
            operaciones.agregar_libro(t, a, p, cat)

        elif op == "2":
            libros = operaciones.listar_libros()
            if libros:
                print("\nID | Título | Autor | Precio | Categoria")
                print("---------------------------------------------")
                for x in libros:
                    print(f"{x.id:<2} {x.titulo:<20} {x.autor:<18} {x.precio:>6.2f} {x.categoria.nombre}")
            else:
                print("No hay registros.")

        elif op == "3":
            cat = input("Nombre de categoría: ")
            libros = operaciones.buscar_por_categoria(cat)
            if libros:
                for x in libros:
                    print(x)
            else:
                print("No se encontraron libros en esa categoría.")

        elif op == "4":
            t = input("Título: ")
            try:
                np = float(input("Nuevo precio: "))
            except ValueError:
                print("Precio inválido.")
                continue
            actualizado = operaciones.actualizar_precio(t, np)
            print("Actualizado." if actualizado else "No se encontró el título.")

        elif op == "5":
            t = input("Título a eliminar: ")
            n = operaciones.eliminar_por_titulo(t)
            print(f"Registros eliminados: {n}")

        elif op == "6":
            cats = operaciones.listar_categorias()
            for c in cats:
                print(c)

        elif op == "7":
            nombre = input("Nombre categoría: ")
            operaciones.crear_categoria(nombre)

        elif op == "8":
            nombre = input("Nombre categoría a eliminar: ")
            n = operaciones.eliminar_categoria(nombre)
            print(f"Categorias eliminadas: {n}")

        elif op == "9":
            print("Fin de la sesión.")
            break

        else:
            print("Opción no válida.")

if __name__ == "__main__":
    mostrar_menu()
