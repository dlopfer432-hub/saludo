def saludar(nombre):
    return f"Hola de nuevo, {nombre}"

def despedir(nombre):
    return f"Hola, {nombre}"

if __name__ == "__main__":
    nombre=input("Ingresa tu nombre: ")
    print(despedir(nombre))
    print(saludar(nombre))


