# Lista incial
lista = ['Leche','Avena','Platano']
print(lista)

# Menu de Opciones
print(''' OPCIONES
    |AÑADIR|
    |QUITAR|
    |REVISAR|
    ''')
# Captura de Decision
opcion = input('Escriba una opcion: ')

# Ejecutar Accion (if) + Resultado
if opcion == 'AÑADIR':
    art_añad = input('¿Que articulo quiere añadir? ')
    lista.append(art_añad)
    print(f'Lista confirmada: {lista}')
elif opcion == 'QUITAR':
    art_quit = input('¿Que artículo quieres quitar? ')
    lista.remove(art_quit)
    print(f'Lista confirmada: {lista}')
elif opcion == 'REVISAR':
    print(f'Lista confirmada: {lista}')