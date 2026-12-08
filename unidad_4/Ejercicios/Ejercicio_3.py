texto = input("¿Cuantos boletos nescesitas?")
try:
    cantidad=int(texto)
    print(f"Boletos solicitados{cantidad}")
except ValueError:
    print("Escribe un numero entero")
print("Fin del registro")