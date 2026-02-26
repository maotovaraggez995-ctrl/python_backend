def calcular_nivel(python, matemáticas):
    """
    Calcula el promedio entre Python y Matemáticas
    """
    promedio = (python + matemáticas) / 2
    return promedio

def evaluar(nivel, experiencia):
    """
    Evalúa qué tipo de acceso tiene la persona según su nivel y experiencia
    """
    if nivel >= 85 and experiencia:
        return "Acceso Total"
    elif nivel >= 70:
        return "acceso limitado"
    else:
        return "acceso denegado"

def sistema_ia(nombre, python, matemáticas, experiencia=False):
    """
    Sistema que evalúa si una persona puede entrar al laboratorio
    """
    nivel = calcular_nivel(python, matemáticas)
    
    resultado = evaluar(nivel, experiencia)
    
    mensaje = f"--- Resultado para {nombre} ---\n"
    mensaje += f"Nivel de Python: {python}\n"
    mensaje += f"Nivel de Matemáticas: {matemáticas}\n"
    mensaje += f"Promedio: {nivel:.2f}\n"
    mensaje += f"Experiencia en IA: {experiencia}\n"
    mensaje += f"Acceso: {resultado}\n"
    mensaje += "-" * 30
    
    return mensaje

print(sistema_ia(nombre="Ana", python=90, matemáticas=85, experiencia=True))

print(sistema_ia(nombre="Carlos", python=75, matemáticas=70))  # experiencia=False por defecto

print(sistema_ia(nombre="María", python=60, matemáticas=50, experiencia=False))

# Más ejemplos variados
print(sistema_ia("Juan", 95, 92, True))
print(sistema_ia("Laura", 80, 75, True))
print(sistema_ia("Pedro", 85, 80, experiencia=False))