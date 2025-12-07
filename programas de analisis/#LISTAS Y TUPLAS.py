#LISTAS Y TUPLAS
def mostrar_menu():
    print("\n¿Qué desea hacer?")
    print("1. Agregar")
    print("2. Consultar")
    print("3. Eliminar")
    print("4. Salir")
    return input("Seleccione una opción (1, 2, 3, 4): ")

def agregar_elemento(lista1, lista2):
    lista_seleccionada = input("¿En qué lista desea agregar el elemento? (1 o 2): ")
    elemento = input("Ingrese el elemento a agregar: ")
    if lista_seleccionada == "1":
        lista1.append(elemento)
        print(f"'{elemento}' ha sido agregado a la lista 1.")
    elif lista_seleccionada == "2":
        lista2.append(elemento)
        print(f"'{elemento}' ha sido agregado a la lista 2.")
    else:
        print("Opción no válida. Intente nuevamente.")

def consultar_lista(lista1, lista2):
    lista_seleccionada = input("¿Qué lista desea consultar? (1, 2 o ambas): ").strip().lower()
    if lista_seleccionada == "1":
        mostrar_lista(lista1, "Lista 1")
    elif lista_seleccionada == "2":
        mostrar_lista(lista2, "Lista 2")
    elif lista_seleccionada == "ambas":
        mostrar_lista(lista1, "Lista 1")
        mostrar_lista(lista2, "Lista 2")
    else:
        print("Opción no válida. Intente nuevamente.")

def mostrar_lista(lista, nombre_lista):
    print(f"\n{nombre_lista}:")
    if lista:
        for idx, elemento in enumerate(lista):
            print(f"{idx}. {elemento}")
    else:
        print("La lista está vacía.")

def eliminar_elemento(lista1, lista2):
    lista_seleccionada = input("¿De qué lista desea eliminar el elemento? (1, 2 o ambas): ").strip().lower()
    if lista_seleccionada == "1":
        eliminar_de_lista(lista1, "Lista 1")
    elif lista_seleccionada == "2":
        eliminar_de_lista(lista2, "Lista 2")
    elif lista_seleccionada == "ambas":
        eliminar_de_lista(lista1, "Lista 1")
        eliminar_de_lista(lista2, "Lista 2")
    else:
        print("Opción no válida. Intente nuevamente.")

def eliminar_de_lista(lista, nombre_lista):
    if lista:
        print(f"\n{nombre_lista}:")
        mostrar_lista(lista, nombre_lista)
        opcion = input("¿Desea eliminar un elemento por posición o la lista completa? (posición/completa): ").strip().lower()
        if opcion == "posición":
            try:
                posicion = int(input("Ingrese la posición del elemento a eliminar: "))
                if 0 <= posicion < len(lista):
                    eliminado = lista.pop(posicion)
                    print(f"Elemento '{eliminado}' eliminado de {nombre_lista}.")
                else:
                    print("Posición no válida.")
            except ValueError:
                print("Debe ingresar un número entero.")
        elif opcion == "completa":
            lista.clear()
            print(f"Todos los elementos de {nombre_lista} han sido eliminados.")
        else:
            print("Opción no válida. Intente nuevamente.")
    else:
        print(f"{nombre_lista} está vacía.")

def main():
    lista1 = []
    lista2 = []

    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            agregar_elemento(lista1, lista2)
        elif opcion == "2":
            consultar_lista(lista1, lista2)
        elif opcion == "3":
            eliminar_elemento(lista1, lista2)
        elif opcion == "4":
            print("Saliendo del programa. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente nuevamente.")

main()
