def sumar_calificaciones(*calificaciones):
    return sum(calificaciones)
ingles = float(input("Ingresa la calificacion de ingles"))
filosofia = float(input("Ingresa la calificacion de filosofia"))
ciencias_experimentales = float(input("Ingresa la calificacion de ciencias_experimentales"))
programacion = float(input("Ingresa la calificacion de programacion"))

promedio = sumar_calificaciones(ingles, filosofia, ciencias_experimentales, programacion) / 4

print("Tu promedio es:", promedio)



