"""GENERANDO UNA EXCEPCION ---Fatima Michelle Morreno Martinez---"""

def convertir(texto):
    try:
        return int(texto)
    except ValueError:
        return 8

print(convertir("8"))