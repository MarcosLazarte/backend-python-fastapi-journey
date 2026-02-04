LISTA = ["manzana", "uva", "durazno", "uva", "melon", "uva", "uva", "uva", "melon", "manzana", "uva", "manzana", "durazno"]
def freq_map(lista: list[str]) -> dict[str, int]:
    dic: dict[str, int] = {}
    for clave in lista:
        dic[clave] = dic.get(clave, 0) + 1
    return dic

def main() -> None:
    print("4 - Make a string into a dictionary")
    print(f"El diccionario es: {freq_map(LISTA)}")

if __name__ == "__main__":
    main()