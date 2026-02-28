"""
Clase Inventario
Gestiona productos usando un diccionario.
"""

import json
from producto import Producto


class Inventario:
    def __init__(self, archivo="inventario.json"):
        # Diccionario para acceso rápido por ID
        self.productos = {}
        self.archivo = archivo
        self.cargar_desde_archivo()

    # ----------------------------
    # Métodos principales
    # ----------------------------

    def agregar_producto(self, producto):
        if producto.get_id() in self.productos:
            print("Error: ID ya existe.")
            return

        self.productos[producto.get_id()] = producto
        self.guardar_en_archivo()
        print("Producto agregado correctamente.")

    def eliminar_producto(self, id_producto):
        if id_producto in self.productos:
            del self.productos[id_producto]
            self.guardar_en_archivo()
            print("Producto eliminado.")
        else:
            print("Producto no encontrado.")

    def actualizar_producto(self, id_producto, cantidad=None, precio=None):
        if id_producto in self.productos:
            if cantidad is not None:
                self.productos[id_producto].set_cantidad(cantidad)
            if precio is not None:
                self.productos[id_producto].set_precio(precio)

            self.guardar_en_archivo()
            print("Producto actualizado.")
        else:
            print("Producto no encontrado.")

    def buscar_por_nombre(self, nombre):
        encontrados = [
            p for p in self.productos.values()
            if nombre.lower() in p.get_nombre().lower()
        ]

        if encontrados:
            for p in encontrados:
                self.mostrar_producto(p)
        else:
            print("No se encontraron productos.")

    def mostrar_todos(self):
        if not self.productos:
            print("Inventario vacío.")
            return

        for producto in self.productos.values():
            self.mostrar_producto(producto)

    def mostrar_producto(self, producto):
        print(f"""
ID: {producto.get_id()}
Nombre: {producto.get_nombre()}
Cantidad: {producto.get_cantidad()}
Precio: ${producto.get_precio()}
------------------------
""")

    # ----------------------------
    # Manejo de Archivos
    # ----------------------------

    def guardar_en_archivo(self):
        try:
            with open(self.archivo, "w") as f:
                json.dump(
                    {id: p.to_dict() for id, p in self.productos.items()},
                    f,
                    indent=4
                )
        except Exception as e:
            print(f"Error al guardar archivo: {e}")

    def cargar_desde_archivo(self):
        try:
            with open(self.archivo, "r") as f:
                data = json.load(f)
                for id, info in data.items():
                    self.productos[id] = Producto.from_dict(info)
        except FileNotFoundError:
            # Si no existe, lo crea vacío
            self.guardar_en_archivo()
        except Exception as e:
            print(f"Error al cargar archivo: {e}")