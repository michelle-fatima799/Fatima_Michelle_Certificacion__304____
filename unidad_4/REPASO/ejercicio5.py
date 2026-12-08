
entradas = ("12", "doce", "0", "101", "25", " 8 ", "3.5", "1", "100")

total_piezas = 0
entradas_aceptadas = 0

for entrada in entradas:
    try:
        cantidad = int(entrada.strip())

        if cantidad >= 0:
            total_piezas += cantidad
            entradas_aceptadas += 1

    except ValueError:
        print("Entrada inválida:", entrada)

print("Total de piezas:", total_piezas)
print("Entradas aceptadas:", entradas_aceptadas)
