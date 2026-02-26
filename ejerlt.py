pedido = {
    "id_pedido": 101,
    "cliente": "Carlos",
    "fecha": "2026-02-26",
    "items": [  # LISTA de productos
        {
            "nombre": "Hamburguesa",
            "precio": 15000,
            "cantidad": 2
        },
        {
            "nombre": "Papas",
            "precio": 5000,
            "cantidad": 1
        }
    ],
    "ubicacion_entrega": (4.712, -74.072),  # TUPLA
    "pagado": False
}

print("Pedido:")
print("Keys del pedido:")
print(pedido.keys())

print("\nValues del pedido:")
print(pedido.values())

print("\nItems del pedido:")
for clave, valor in pedido.items():
    print(f"{clave}: {valor}")

print("\nProductos del pedido:")
for producto in pedido["items"]:
    print(f"- {producto['nombre']} x{producto['cantidad']} = ${producto['precio'] * producto['cantidad']}")