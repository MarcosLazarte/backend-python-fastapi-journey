def read_lines_safe(ruta: str) -> list[str]:
    try:
        with open (ruta, "r", encoding="utf-8") as file:
            return [line.rstrip("\n") for line in file]
    except FileNotFoundError:
        return []


def main() -> None:
    print("\n5-Function read a file, if does not exist return empty list or list of strings")
    path = "data/example.log"
    file_content = read_lines_safe(path)
    for line in file_content:
        print(line)
    if not file_content:
        print("No lines read (file do not exists or empty)")
    print("\n")

if __name__ == "__main__":
    main()