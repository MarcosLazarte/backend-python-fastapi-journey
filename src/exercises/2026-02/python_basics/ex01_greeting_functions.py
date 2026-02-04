def saludar(nombre:str) -> str:
    nombre = nombre.strip()
    return f"Hola {nombre}"

def recibir_nombre() -> str:
    return input ("Ingrese su nombre: ")

def main():
    print("1 - Return input from user with functions")
    nombre = recibir_nombre()
    print(saludar(nombre))

if __name__ == "__main__":
    main()