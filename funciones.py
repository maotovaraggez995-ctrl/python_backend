def crear_evento(nombre: str, organizador, id: int, fecha, lugar: str, costo: float):
    costo_total = costo * 1.15
    return f"nombre del evento: {nombre}\n identificador: {id}\n fecha: {fecha}\n lugar: {lugar}\n costo total: {costo}"

print("creando evento")
res = crear_evento("sancocho", 1, 26, "26-02-2026", "mi casa", 100)
print(res)

res2 = crear_evento("pizza", 2, 30, "30-06-2024", "Agora ctpi", 200)
print(res2)


res4 = crear_evento(nombre="juntada de therians", organizador=4, id=15, fecha="30-06-2024", lugar="Agora ctpi", costo=0)
print(res4)