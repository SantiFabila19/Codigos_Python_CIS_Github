import string

def contar_palabras(nombre_archivo_entrada, nombre_archivo_salida):
    with open(nombre_archivo_entrada, 'r', encoding='utf-8') as archivo:
        texto = archivo.read()
    texto = texto.lower()
    texto = texto.translate(str.maketrans('', '', string.punctuation))
    palabras = texto.split()
    conteo = {}
    
    for palabra in palabras:
        conteo[palabra] = conteo.get(palabra, 0) + 1
    palabras_objetivo = ["dostoievski", "sinónimos", "horiki", "humanos", "miedo", "palabras"]
    
    with open(nombre_archivo_salida, 'w', encoding='utf-8') as salida:
        salida.write("| CONTEO DE PALABRAS |\n\n")
        for palabra in palabras_objetivo:
            cantidad = conteo.get(palabra, 0)
            salida.write(f"| {palabra}: {cantidad} ")
    print(f"Conteo guardado en '{nombre_archivo_salida}' correctamente.")

contar_palabras('Curso IEEE CIS UPIITA - IPN\Módulo 1\Material Extra\EjercicioEntrevista.txt',"ConteoEjercicioEntrevista.txt")