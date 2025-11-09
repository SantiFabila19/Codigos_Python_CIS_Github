# Entrada de datos y modificaciones a lista
nombre = input('Ingresa tu nomnre: ')
año_de_nacimiento = int(input('Ingresa tu año de nacimiento: '))
videojuegos_favs = input('Menciona tus tres videojuegos favoritos (COD, GTA, LOL): ')
perfil = [nombre]
edad = 2025 - año_de_nacimiento
perfil.append(edad)
lista_juegos = videojuegos_favs.split(', ')
perfil.extend(lista_juegos)
perfil.insert(0,True)
print(perfil)
juego_favorito = perfil.pop(3)

# Comprobaciones logicas
es_mayor_de_edad = edad >= 18
nombre_largo = not len(nombre) <= 10
es_gamer_retro = "pacman" in perfil

# Resultados
print(f'Tu perfil: {perfil}')
print(f'Tu juego favorito: {juego_favorito}')
print(f'''Según tus datos:
        Mayor de edad | {es_mayor_de_edad}
        Nombre largo | {nombre_largo}
        Gamer retro | {es_gamer_retro}''')