def repartir(total,texto):
    try:
        return total / int(texto)
    except ValueError as error:
        print(f"escribe un entero({error}")
    except ZeroDivisionError:
        print("debe haber al menos una persona")
    return None

for entrada in ("20","5"):
    print(repartir(12,entrada))
for entrada in ("20","0"):
    print(repartir(12,entrada))
for entrada in ("20","5.5"):
    print(repartir(12,entrada))

    