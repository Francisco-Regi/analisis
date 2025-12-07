#cadena
def contar_letras():
    palabra = input("Ingrese una palabra: ").strip()
    
    numero_de_letras = len(palabra)
    
    print(f"La palabra '{palabra}' tiene {numero_de_letras} letras.")

contar_letras()
