# 1) Vamos a solicitar al usuario la cantidad de alumnos que vamos a registrar
num_alumnos = int(input('Número de alumnos a registrar: '))

# 2) Vamos a pedirle al usuario el nombre y la calificación de cada alumno, (Estas las vamos a guardar en listas, una para los nombres, y otra para las calificaciones)
nombres = []
calificaciones = []
for i in range(num_alumnos):
    nombre = input('Nombre completo del alumno/a: ')
    calificacion = int(input('Calificación del alumno/a: '))
    nombres.append(nombre)
    calificaciones.append(calificacion)

# 3) Vamos a crear tres listas vacías (Aprobados, reprobados y excelentes)
aprobados = []
reprobados = []
excelentes = []

# 4) Vamos a calcular el promedio general del grupo
promedio = sum(calificaciones)/num_alumnos

# 5) Clasificar a todos los alumnos de acuerdo a su calificación, y pasar su nombre a su correspondiente lista. (Reprobados < 5, aprobados >6, excelentes =10)
for i in range(num_alumnos):
    if calificaciones[i] < 6:
        reprobados.append(nombres[i])
    elif 6 <= calificaciones[i] < 10:
        aprobados.append(nombres[i])
    elif calificaciones[i] == 10:
        excelentes.append(nombres[i])

# 6) Al final imprimir toda la información: Numero total de estudiantes | Promedio del salón | Calificación mas baja y  más alta | Imprimir las listas de excelentes, aprobados y reprobados
print(f'''  Numero total de estudiantes | {num_alumnos}
            Promeido del salon | {promedio}
            Calificacion mas baja | {min(calificaciones)}
            Calificacion mas alta | {max(calificaciones)}
            Excelentes | {excelentes}
            Aprobados | {aprobados}
            Reprobados | {reprobados}''')