LISTA = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]

def buscar_pares (lista: list[int]) -> list[int]:
    lista_pares=[]
    for num in lista:
        if num%2 == 0:
            lista_pares.append(num)
    return lista_pares

def main() -> None:
    print("3 - Input list of numbers, return just the even ones")
    print(f"Lista de numeros pares es: {buscar_pares(LISTA)}")


if __name__ == "__main__":
    main()