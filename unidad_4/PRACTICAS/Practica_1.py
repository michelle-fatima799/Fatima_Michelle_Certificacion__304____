def convertir_minutos_a_horas(minutos):
    horas = int
    minutos_restantes= int(minutos)
    return minutos / 60
try:
   minutos = int(input("¿Cuantos minutos quieres convertir a horas?:"))
   horas = convertir_minutos_a_horas(minutos)
except ValueError:
   print("El dato no es entero")
except ZeroDivisionError:
   print("No se puede dividir entre cero")
else:
    print(f"{minutos} minutos son {horas} horas")
finally:
    print("Programa finalizado")    