#FATIMA MICHELLE MORENO MARTINEZ
"""Demuestra como crear,verificar y eliminar un archivo de puebra"""
import os 
from tempfile import TemporaryDirectory
#Crea una carpeta temporal que se limpia al salir del bloque with.
with TemporaryDirectory() as carpeta:
    #Construye la ruta del borrardor.txt dentro de la caroeta temporal.
    ruta = os.path.join(carpeta,"borrador.txt")
    #El modo "x"crea un archivo nuevo y evita sobreescribir uno existente.
    with open(ruta, "x", encoding="utf-8") as archivo:
        archivo.write("prueba de eliminacion\n")
    #Exists() comprueba si la ruta existe a isfile() si es un archivo.
    print("Existe", os.path.exists(ruta))
    print("El archivo:", os.path.isfile(ruta))
    #Bloque with de open() ya cerro el archivo.Ahora se puede eliminar.
    os.remove(ruta)
    print("Aun existe:", os.path.exists(ruta))