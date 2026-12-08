with open("asistentes.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Ana\nLuis\n")
with open("asistentes.txt", "a", encoding="utf-8") as archivo:
    archivo.write("Marta\n")
with open("asistentes.txt", "r", encoding="utf-8") as archivo:
    for linea in archivo:
        print(linea.rstrip("\n"))