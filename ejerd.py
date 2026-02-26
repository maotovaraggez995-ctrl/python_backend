comidas_rapidas = {
    "hamburguesa": {
        "precio": 15000,
        "calorias": 800,
        "ingredientes": ["pan", "carne", "queso"]
    },
    "perro_caliente": {
        "precio": 12000,
        "calorias": 600,
        "ingredientes": ["pan", "salchicha", "salsas"]
    },
    "pizza": {
        "precio": 25000,
        "calorias": 1200,
        "ingredientes": ["masa", "queso", "pepperoni"]
    }
}

print("comidas rapidas:")
print("Keys (nombres de comidas):")
print(comidas_rapidas.keys())

print("\nValues (detalles de cada comida):")
for valor in comidas_rapidas.values():
    print(valor)

print("\nItems (nombre y detalle):")
for item in comidas_rapidas.items():
    print(item)