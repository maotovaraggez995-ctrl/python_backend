evento ={
    "id": 15,
    "nombre": "juntada de therians",
    "fecha": "2024-06-30",
    "lugar": "Agora ctpi ",
}
evento2 ={
    "id": 12,
    "nombre": "partido de futbol",
    "fecha": "2026-02-30",
    "lugar": "polideportivo la paz ",
    "requisitos": "tener ganas de jugar",
    "organizador": {"pineda", "rodriguez", "muñoz"},
    "datosInvitados": {
        "Carlos": {
            "edad": 25,
            "genero": "masculino",
            "animal": "lobo",
            "therian": True,
        },
    }
}
# print(evento)
# print(type(evento))
# print(evento["nombre"])
# print(evento2["lugar"])
# print(evento2["datosInvitados"]["Carlos"]["therian"])
# print(evento2.keys())
# print(evento2.values())
# print(evento2.items())
values = evento2.values()
print(values)
evento["correo_organizador"] = "organizador@eventos.com"
evento["lugar"] = "adso 3"
evento["coordenadas"] = (4.123, -72.456, 0.0)
evento2["organizador"] = ["pineda", "rodriguez", "muñoz"]
print(evento2["organizador"])
print(evento["coordenadas"][-1])
for req in evento2["requisitos"]:
    print(req)
for item in evento2.items():
    print(item)