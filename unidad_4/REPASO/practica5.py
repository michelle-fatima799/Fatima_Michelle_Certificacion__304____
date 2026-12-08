def convertir(texto):
    try:
        return int(texto)
    finally:
        print("fin de la conversacion")

print(convertir("8"))
try:
    convertir("ocho")
except ValueError:
    print("el codigo que llamo detecto error")
