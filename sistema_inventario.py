"""
Sistema Avanzado de Gestión de Inventario

Nombre: Nathalia Teresa Barreiro Castro
Asignatura: Programación Orientada a Objetos POO "E"
Profesor: SANCHEZ ZUÑIGA RAUL GUSTAVO
Fecha: 1/03/2026
Descripción:
Sistema de gestión de inventarios que utiliza POO, colecciones
(diccionarios), almacenamiento en archivos JSON y manejo de excepciones.
"""
"""
"""
from inventario import Inventario
from producto import Producto


def menu():
    print("""
===== SISTEMA AVANZADO DE INVENTARIO =====
1. Agregar producto
2. Eliminar producto
3. Actualizar producto
4. Buscar producto por nombre
5. Mostrar todos
6. Salir
""")


def main():
    inventario = Inventario()

    while True:
        menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            id_producto = input("ID: ")
            nombre = input("Nombre: ")
            cantidad = int(input("Cantidad: "))
            precio = float(input("Precio: "))

            producto = Producto(id_producto, nombre, cantidad, precio)
            inventario.agregar_producto(producto)

        elif opcion == "2":
            id_producto = input("ID a eliminar: ")
            inventario.eliminar_producto(id_producto)

        elif opcion == "3":
            id_producto = input("ID a actualizar: ")
            cantidad = int(input("Nueva cantidad: "))
            precio = float(input("Nuevo precio: "))
            inventario.actualizar_producto(id_producto, cantidad, precio)

        elif opcion == "4":
            nombre = input("Nombre a buscar: ")
            inventario.buscar_por_nombre(nombre)

        elif opcion == "5":
            inventario.mostrar_todos()

        elif opcion == "6":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()