def costo_boletos(cantidad):
    if cantidad <=0:
        raise ValueError("la cantidad debe ser positiva")
    else:
        return cantidad*60
try:
    print(costo_boletos(0))
except ValueError as error:
    print(error)
total=costo_boletos(8)
print(total)