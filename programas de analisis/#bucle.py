print("bienvenido a un sistema de bucle para las tablas de multiplicar")
def crear_tabla_multiplicar():
    while True:
        try:
            numero = int(input("que tabla deseas ver: "))
            hasta = int(input("Ingrese hasta qué número quiere que llegue la tabla: "))
            break
        except ValueError:
            print("Por favor, ingrese un número entero válido.")

    print(f"\nTabla de multiplicar del {numero} hasta el {hasta}:\n")

    for i in range(1, hasta + 1):
        print(f"{numero} x {i} = {numero * i}")

# SIMULACION DE PRINCIPAL PARA EJECUTAR EL PROGRAMA
crear_tabla_multiplicar()

