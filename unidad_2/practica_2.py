#FATIMA MICHELLE MORENO MARTINEZ
def calcular_promedio(n1,n2,n3):
    promedio = (n1+n2+n3)

    if promedio >10:
        raise Exception("el promedio no debe ser mayor a 10")

    return promedio
numero1 = float(input("Ingrese el primer numero"))
numero2 = float(input("Ingrese el segundo numero"))
numero3 = float(input("Ingrese el primer numero"))
calcular_promedio(numero1, numero2, numero3)