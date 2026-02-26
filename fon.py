def saludar():
    return "Hola, mundo!"

def ejecutarsaludo(func):
    return func()
    
    
print(ejecutarsaludo(saludar))