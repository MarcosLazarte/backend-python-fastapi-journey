import random

LINEAS = [#Lista de lineas para pruebas
    "INFO Usuario logueado",
    "WARN Memoria alta",
    "ERROR Database timeout",
    "INFO Proceso finalizado",
    "ERROR Fallo autenticacion"
    ]

def find_error(linea:str) -> bool:
    if "ERROR" in linea:
        return True
    return False

def main() -> None:
    print("2 - Function look for ERROR in lines")
    linea = random.choice(LINEAS)
    print(f"La linea es: {linea}")
    print(f"Existe un error? {find_error(linea)}")

if __name__ == "__main__":
    main()