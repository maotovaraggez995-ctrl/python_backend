print("\ncombinando set, while y for")

# Set de productos en promoción
promociones = {"hamburguesa", "pizza", "gaseosa"}
carrito = []
total = 0

print("Productos en promoción:", promociones)

while True:
    print("\nselecciona producto")
    producto = input("Producto (o 'pagar' para finalizar): ").lower()
    
    if producto == "pagar":
        break
    
    precio = int(input("Precio: "))
    carrito.append({"producto": producto, "precio": precio})
    total += precio
    
    # Verificar si está en promoción usando set
    if producto in promociones:
        print(f" ¡{producto} está en promoción! Lleva otro a mitad de precio")

print("\nfactura:")
for i, item in enumerate(carrito, 1):
    print(f"{i}. {item['producto']}: ${item['precio']}")

print(f"\nTOTAL: ${total}")

# Productos únicos comprados (usando set)
productos_unicos = {item["producto"] for item in carrito}
print(f"Productos diferentes comprados: {productos_unicos}")
print(f"Cantidad de productos diferentes: {len(productos_unicos)}")