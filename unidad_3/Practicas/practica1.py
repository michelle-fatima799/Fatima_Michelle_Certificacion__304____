def crear_archivo():
    nombre = input("Escribe tu nombre:")
    grupo = input("Escribe tu grupo:")
    promedio = input("Escribe tu promedio")
try:
    with open("datos.txt","x", encoding="utf-8") as archivo:
       archivo.write("nombre:,cecilia\n")
       archivo.write("grupo:,304\n")
       archivo.write("promedio:,7.8\n")
       print("archivo creado")
except FileExistsError:
    print("El archivo ya existe")
def leer_archivo():
    #practica2-mostrar datos
    archivo = open("datos.txt","r")
    contenido = archivo.read()

    print("datos guardados")
    print(contenido)
print("1.crear archivo")
print("2.leer archivo")
opcion=int(input("introduce tu opcion (1/2)"))
if opcion==1:
    crear_archivo()
else:
    leer_archivo()