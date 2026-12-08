def resumir_calificacion(calificaciones):
    menor=min(calificaciones)
    mayor=max(calificaciones)
    promedio=sum(calificaciones)/ len(calificaciones)
    return menor,mayor,promedio
minima,maxima,media=resumir_calificacion[(80,90,100)]
print(minima,maxima,media)