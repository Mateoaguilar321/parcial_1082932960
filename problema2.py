from __future__ import annotations


def solicitar_entero_positivo(prompt: str) -> int:
    while True:
        try:
            valor = int(input(prompt))
            if valor <= 0:
                print("Debe ser un número entero positivo.")
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Debe ingresar un número entero.")


def solicitar_flotante_positivo(prompt: str) -> float:
    while True:
        try:
            valor = float(input(prompt))
            if valor <= 0:
                print("Debe ser un número positivo.")
                continue
            return valor
        except ValueError:
            print("Entrada inválida. Debe ingresar un número.")


def agregar_producto(inventario: dict[str, dict], nombre: str, cantidad: int, precio: float) -> None:
    """Agrega un producto al inventario o actualiza si ya existe."""
    if nombre in inventario:
        inventario[nombre]["cantidad"] += cantidad
        inventario[nombre]["precio"] = precio
    else:
        inventario[nombre] = {"cantidad": cantidad, "precio": precio}


def ver_inventario(inventario: dict[str, dict]) -> None:
    """Muestra todos los productos y el total en pesos."""
    if not inventario:
        print("El inventario está vacío.")
        return

    total_general = 0.0
    print("\nInventario:")
    print("------------------------------")
    for nombre, datos in inventario.items():
        subtotal = datos["cantidad"] * datos["precio"]
        total_general += subtotal
        print(f"{nombre}: {datos['cantidad']} unidades x ${datos['precio']:.2f} = ${subtotal:.2f}")
    print("------------------------------")
    print(f"Total en pesos: ${total_general:.2f}\n")


def buscar_producto(inventario: dict[str, dict], nombre: str) -> dict | None:
    """Devuelve el producto si existe, o None si no."""
    return inventario.get(nombre)


def actualizar_cantidad(inventario: dict[str, dict], nombre: str, cantidad: int) -> bool:
    """Actualiza la cantidad de un producto. Devuelve True si se actualizó, False si no existe."""
    producto = inventario.get(nombre)
    if producto is None:
        return False
    producto["cantidad"] = cantidad
    return True


def eliminar_producto(inventario: dict[str, dict], nombre: str) -> bool:
    """Elimina un producto. Devuelve True si se eliminó, False si no existe."""
    if nombre in inventario:
        del inventario[nombre]
        return True
    return False


def menu() -> None:
    inventario: dict[str, dict] = {}

    while True:
        print("\nMenú de inventario")
        print("1. Agregar producto")
        print("2. Ver inventario")
        print("3. Buscar producto")
        print("4. Actualizar cantidad")
        print("5. Eliminar producto")
        print("6. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            nombre = input("Nombre del producto: ").strip()
            cantidad = solicitar_entero_positivo("Cantidad: ")
            precio = solicitar_flotante_positivo("Precio por unidad: ")
            agregar_producto(inventario, nombre, cantidad, precio)
            print(f"Producto '{nombre}' agregado/actualizado.")

        elif opcion == "2":
            ver_inventario(inventario)

        elif opcion == "3":
            nombre = input("Nombre del producto a buscar: ").strip()
            producto = buscar_producto(inventario, nombre)
            if producto:
                subtotal = producto["cantidad"] * producto["precio"]
                print(f"{nombre}: {producto['cantidad']} unidades x ${producto['precio']:.2f} = ${subtotal:.2f}")
            else:
                print(f"Producto '{nombre}' no encontrado.")

        elif opcion == "4":
            nombre = input("Nombre del producto a actualizar: ").strip()
            if nombre not in inventario:
                print(f"Producto '{nombre}' no existe.")
            else:
                cantidad = solicitar_entero_positivo("Nueva cantidad: ")
                actualizar_cantidad(inventario, nombre, cantidad)
                print(f"Cantidad de '{nombre}' actualizada a {cantidad}.")

        elif opcion == "5":
            nombre = input("Nombre del producto a eliminar: ").strip()
            if eliminar_producto(inventario, nombre):
                print(f"Producto '{nombre}' eliminado.")
            else:
                print(f"Producto '{nombre}' no existe.")

        elif opcion == "6":
            print("Saliendo...")
            break

        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    menu()
