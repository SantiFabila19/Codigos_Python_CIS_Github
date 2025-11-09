#Realiza un programa que pida nombre, edad, frase favorita, cantidad de dinero disponible y 
# un mensaje personalizado donde se impriman todos los datos en conjunto

print('Cuestionario Personalizado')
nombre = input('Escribe tu nombre completo: ')
edad = int(input('Ingresa tu edad: '))
frase_favorita = input('¿Cuál es tu frase favorita? ')
cantidad_dinero = float(input('Ingresa tu cantidad de dinero en el banco: '))

print(f'''Tus respuestas:
      Nombre Completo | {nombre}
      Edad | {edad}
      Frase Favorita | {frase_favorita}
      Cantidad de dinero | ${cantidad_dinero}
      ''')