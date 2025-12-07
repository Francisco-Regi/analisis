#leer tipo de deato
def identificar_tipo_dato():
    entrada = input("Ingrese algo: ").strip()

    # número entero
    if entrada.isdigit() or (entrada[0] == '-' and entrada[1:].isdigit()):
        print("Es un número entero.")
    # (flotante)
    elif entrada.replace('.', '', 1).isdigit() and entrada.count('.') == 1:
        print("Es un número decimal (flotante).")
    #cadena de texto
    else:
        print("Es una cadena de texto.")

#MAIN
identificar_tipo_dato()
