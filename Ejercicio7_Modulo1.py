estudiantes = {}
materias_validas = ('Ing. de la energía Solar','Ing. de la energía Eólica','Ing. de la energía Nuclear','Ing. de la energía Hidráulica')

while True:
    print('\nMenu de Opciones')
    print('''1. Registrar | 2. Buscar | 3. Promedio | 4. Ver todos | 5. Cursos unicos | 6. Salir''')
    try:
        opcion = int(input('Elije el numero de la opcion a elegir: ').strip())
    except ValueError:
        print('Error | Ingrese un numero valido segun la opcion')
        continue

    if opcion == 1:
        try:
            id_alumno = input('Ingresa el ID del alumno [XXXX]: ').strip()
            if not id_alumno:
                print('Error | ID no valido.')
                continue
            if id_alumno in estudiantes:
                print('Error | ID ya registrado.')
                continue

            nombre = input('Ingresa el nombre del alumno: ').strip()
            if not nombre:
                print('Error | Nombre no valido.')
                continue

            print('\nMaterias válidas:')
            for m in materias_validas:
                print(f'|-{m}-|')

            materia = input('Ingresa la materia del alumno (copia exactamente): ').strip()
            if materia not in materias_validas:
                print('Error | Materia no válida, elige una de las materias existentes.')
                continue

            calificaciones = []
            for i in range(3):
                while True:
                    cal = float(input(f'Ingresa la calificación {i+1} (0-10): ').strip())
                    try:
                        if 0 <= cal <= 10:
                            calificaciones.append(cal)
                            break
                        else:
                            print('Error | La calificación debe estar entre 0 y 10.')
                    except ValueError:
                        print('Error | Entrada no válida, ingrese un número.')

            estudiantes[id_alumno] = {
                'nombre': nombre,
                'materia': materia,
                'calificaciones': calificaciones
            }

            print(f"Alumno '{nombre}' (ID: {id_alumno}) registrado correctamente.")
        except Exception as e:
            print(f'Error | Ocurrió un problema durante el registro: {e}')

    elif opcion == 2:
        id_buscar = input('Ingresa el ID del alumno a buscar: ').strip()
        if not id_buscar:
            print('Error | El ID no puede estar vacío.')
            continue
        if id_buscar in estudiantes:
            datos = estudiantes[id_buscar]
            print(f'\nID: {id_buscar}')
            print(f'Nombre: {datos["nombre"]}')
            print(f'Materia: {datos["materia"]}')
            print(f'Calificaciones: {datos["calificaciones"]}')
        else:
            print('Error | No se encontró un alumno con ese ID.')

    elif opcion == 3:
        id_prom = input('Ingresa el ID del alumno para calcular su promedio: ').strip()
        if not id_prom:
            print('Error | El ID no puede estar vacío.')
            continue
        if id_prom in estudiantes:
            califs = estudiantes[id_prom].get('calificaciones', [])
            if not califs:
                print('Error | El alumno no tiene calificaciones registradas.')
                continue
            promedio = sum(califs) / len(califs)
            print(f'Promedio de {estudiantes[id_prom]["nombre"]} (ID: {id_prom}): {promedio:.2f}')
        else:
            print('Error | No existe un alumno con ese ID.')

    elif opcion == 4:
        if not estudiantes:
            print('No hay alumnos registrados.')
        else:
            print('\nLista de alumnos registrados:')
            for id_alumno, datos in estudiantes.items():
                print(f'ID: {id_alumno} | Nombre: {datos["nombre"]} | Materia: {datos["materia"]}')

    elif opcion == 5:
        if not estudiantes:
            print('No hay materias registradas aún.')
        else:
            materias = {datos['materia'] for datos in estudiantes.values()}
            print('\nMaterias únicas registradas:')
            for m in sorted(materias):
                print(f'- {m}')

    elif opcion == 6:
        print('Menu cerrado, hasta pronto')
        break

    else:
        print('Error | Opcion no válida, intente de nuevo.')