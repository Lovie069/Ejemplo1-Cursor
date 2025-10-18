#Programa para contar palabras en un archivo de texto
#1. Pedir al usario la ruta de un archivo de texto
#2. Leer el contenido del archivo
#3. Separar en palabras
#4. Contar el número total de palabras
#5. Mostar las 10 palabras más más frecuentes y su conteo


archivo = input("Ingrese la ruta del archivo de texto: ").strip().strip('"').strip("'")
try:
    try:
        with open(archivo, 'r', encoding='utf-8') as file:
            contenido = file.read()
    except UnicodeDecodeError:
        with open(archivo, 'r', encoding='latin-1') as file:
            contenido = file.read()
except FileNotFoundError:
    print(f"El archivo {archivo} no fue encontrado.")
    exit(1)
except PermissionError:
    print(f"Permiso denegado para leer: {archivo}")
    exit(1)


# Separar en palabras

import re
palabras = re.findall(r"\w+", contenido.lower())
total_palabras = len(palabras)
print(f"El total de palabras es: {total_palabras}")


# Contar las palabras más frecuentes
from collections import Counter
mas_frecuentes = Counter(palabras).most_common(10)
print("\nLas 10 palabras más frecuentes:")
for palabra, conteo in mas_frecuentes:
    print(f"{palabra}: {conteo}")