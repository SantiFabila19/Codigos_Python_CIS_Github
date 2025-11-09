lista_espacial = ['satelite','cohete','traje']

while True:
    print('\n | Menu de Inventario de Estacion Espacial | ')
    print(' | añadir | quitar | ver | inspeccionar | salir | \n')
    opcion = input('Escriba la opcion a elegir: ').strip().lower()
    
    if opcion == 'añadir':
        nuevo_art = input('Ingrese el nuevo artículo espacial a la lista: ').strip()
        lista_espacial.append(nuevo_art)
        print(f'Accion confirmada | Su lista queda asi: {lista_espacial}')
        
    elif opcion == 'quitar':
        eliminar_art = input(f'Esta es la lista actual: {lista_espacial} | Ingrese el articulo a eliminar: ')
        if eliminar_art in lista_espacial:
            lista_espacial.remove(eliminar_art)
            print(f'Accion confirmada | Su lista queda asi: {lista_espacial}')
        else:
            print('Error | Ese ítem no existe o no hay items en el inventario.')
            
    elif opcion == 'ver':
        if lista_espacial:
            print(sorted(lista_espacial))
        else:
            print('La lista del inventario esta vacia, añada algun articulo.')
            
    elif opcion == 'inspeccionar':
        if lista_espacial:
            try:
                num_item = int(input(f'Numero de item a inspeccionar (hay {len(lista_espacial)} items): '))
                num_item_final = num_item - 1
                if 0 <= num_item_final < len(lista_espacial):
                    print(f'El item {num_item} es {lista_espacial[num_item_final]}')
                    print(f'Accion confirmada | Su lista queda asi: {lista_espacial}')
                else:
                    print(f'Numero no valido, vuelva a intentarlo.')
            except ValueError:
                print('Error | Ingrese un numero valido.')
        else:
            print('Error | No hay articulos en la lista para inspeccionar, añada alguno.')
            
    elif opcion == 'salir':
        print('Gracias por editar tu lista espacial.')
        break
    
    else:
        print('Opcion no valida, vuelva a intentar.')