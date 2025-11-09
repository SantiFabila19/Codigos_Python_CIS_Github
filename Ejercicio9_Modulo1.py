tipos_entrada_validos = ('Observación','Prueba','Error','Mantenimiento')
nombre_archivo = 'laboratorio.txt'

def registrar_entrada():
    print('\nTipos de entrada válidos:')
    for t in tipos_entrada_validos:
        print(f'- {t}')
    tipo = input('Ingresa el tipo de la entrada (copia exactamente): ').strip()
    if tipo not in tipos_entrada_validos:
        print('Error | Tipo de entrada no válido.')
        return
    descripcion = input('Ingresa la descripción de la entrada: ').strip()
    if not descripcion:
        print('Error | Descripción no puede estar vacía.')
        return
    linea = f'Tipo: {tipo} | Descripcion: {descripcion}\n'
    try:
        with open(nombre_archivo, 'a', encoding='utf-8') as f:
            f.write(linea)
        print('Entrada registrada correctamente en el log.')
    except Exception as e:
        print(f'Error | No se pudo escribir en el archivo: {e}')

def ver_log():
    try:
        with open(nombre_archivo, 'r', encoding='utf-8') as f:
            contenido = f.read()
        if not contenido:
            print('El log está vacío o no se ha creado.')
        else:
            print('\nContenido del log:')
            print(contenido)
    except FileNotFoundError:
        print('El log está vacío o no se ha creado.')
    except Exception as e:
        print(f'Error | No se pudo leer el archivo: {e}')

def main():
    while True:
        print('\nMenu de Opciones')
        print('1. Registrar | 2. Ver_log | 3. Salir')
        opcion = input('Elije el numero de la opcion a elegir: ').strip()
        if opcion == '1':
            registrar_entrada()
        elif opcion == '2':
            ver_log()
        elif opcion == '3':
            print('Cerrando cuaderno de laboratorio...')
            break
        else:
            print('Error | Opcion no válida, intente de nuevo.')

if __name__ == '__main__':
    main()