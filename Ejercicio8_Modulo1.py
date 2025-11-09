base_de_partes = {}
componentes_validos = ('Motor','Sensor','Batería','Chasis')

def registrar_parte():
    try:
        sn = input('Ingresa el Número de Serie (ej. SN-1001): ').strip()
        if not sn:
            print('Error | Número de Serie no válido.')
            return
        if sn in base_de_partes:
            print('Error | Número de Serie ya registrado.')
            return

        print('\nComponentes válidos:')
        for c in componentes_validos:
            print(f'|-{c}-|')
        tipo = input('Ingresa el tipo de componente (copia exactamente): ').strip()
        if tipo not in componentes_validos:
            print('Error | Tipo de componente no válido.')
            return

        resultados = []
        for i in range(3):
            while True:
                entrada = input(f'Ingresa el resultado de la prueba {i+1} (0-100): ').strip()
                try:
                    val = float(entrada)
                    if 0 <= val <= 100:
                        resultados.append(val)
                        break
                    else:
                        print('Error | Valor fuera de rango, ingresa 0-100.')
                except ValueError:
                    print('Error | Entrada no válida, ingrese un número (ej. 95.5).')

        base_de_partes[sn] = {
            'tipo_componente': tipo,
            'resultados_pruebas': resultados,
            'estado': 'Pendiente'
        }
        print(f'Parte {sn} registrada correctamente con estado Pendiente.')
    except Exception as e:
        print(f'Error | Ocurrió un problema al registrar la parte: {e}')

def buscar_parte():
    sn = input('Ingresa el Número de Serie a buscar: ').strip()
    if not sn:
        print('Error | Número de Serie no válido.')
        return
    if sn in base_de_partes:
        datos = base_de_partes[sn]
        print(f'\nS/N: {sn}')
        print(f'Tipo: {datos["tipo_componente"]}')
        print(f'Resultados: {datos["resultados_pruebas"]}')
        print(f'Estado: {datos["estado"]}')
    else:
        print('Error | No se encontró una parte con ese Número de Serie.')

def evaluar_parte():
    sn = input('Ingresa el Número de Serie a evaluar: ').strip()
    if not sn:
        print('Error | Número de Serie no válido.')
        return
    if sn not in base_de_partes:
        print('Error | No existe la parte solicitada.')
        return
    datos = base_de_partes[sn]
    resultados = datos.get('resultados_pruebas', [])
    if len(resultados) != 3:
        print('Error | La parte no tiene 3 resultados registrados.')
        return
    promedio = sum(resultados) / 3
    if promedio >= 90.0:
        datos['estado'] = 'Aprobado'
    else:
        datos['estado'] = 'Rechazado'
    print(f'Parte {sn} evaluada. Promedio: {promedio:.2f} | Nuevo estado: {datos["estado"]}')

def ver_inventario():
    if not base_de_partes:
        print('No hay partes registradas.')
        return
    print('\nInventario resumido:')
    for sn, datos in base_de_partes.items():
        print(f'S/N: {sn} - Tipo: {datos["tipo_componente"]} - Estado: {datos["estado"]}')

def conteo_recursivo(lista_partes, tipo_buscar, indice=0):
    # función recursiva sin usar bucles for/while
    if indice >= len(lista_partes):
        return 0
    actual = lista_partes[indice]
    cuenta = 1 if actual.get('tipo_componente') == tipo_buscar else 0
    return cuenta + conteo_recursivo(lista_partes, tipo_buscar, indice+1)

def contar_tipo():
    print('\nComponentes válidos para conteo:')
    for c in componentes_validos:
        print(f'- {c}')
    tipo = input('Ingresa el tipo de componente a contar: ').strip()
    if tipo not in componentes_validos:
        print('Error | Tipo de componente no válido.')
        return
    lista = list(base_de_partes.values())
    total = conteo_recursivo(lista, tipo)
    print(f'Total de partes del tipo {tipo}: {total}')

def main():
    while True:
        print('\nMenu de Opciones')
        print('''1. Registrar | 2. Buscar | 3. Evaluar | 4. Ver_inventario | 5. Conteo | 6. Salir''')
        try:
            opcion = int(input('Elije el numero de la opcion a elegir: ').strip())
        except ValueError:
            print('Error | Ingrese un numero valido segun la opcion')
            continue

        if opcion == 1:
            registrar_parte()
        elif opcion == 2:
            buscar_parte()
        elif opcion == 3:
            evaluar_parte()
        elif opcion == 4:
            ver_inventario()
        elif opcion == 5:
            contar_tipo()
        elif opcion == 6:
            print('Cerrando sistema de QC...')
            break
        else:
            print('Error | Opcion no válida, intente de nuevo.')

if __name__ == '__main__':
    main()