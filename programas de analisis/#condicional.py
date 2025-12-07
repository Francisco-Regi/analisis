#condicional
def cuestionario_segunda_guerra_mundial():
    preguntas = {
        "¿Comenzó la Segunda Guerra Mundial en 1939? (sí/no): ": "sí",

        "¿Fueron Alemania, Italia y Japón conocidos como las Potencias del Eje? (sí/no): ": "sí",

        "¿Finalizó la Segunda Guerra Mundial en 1946? (sí/no): ": "no",

        "¿Fue la batalla de Stalingrado una victoria para las fuerzas del Eje? (sí/no): ": "no",

        "¿Se lanzó la primera bomba atómica sobre Hiroshima? (sí/no): ": "sí"
    }

    respuestas_aceptadas = {"sí": "sí", "si": "sí", "no": "no"}
    puntaje = 0

    for pregunta, respuesta_correcta in preguntas.items():
        while True:
            respuesta = input(pregunta).strip().lower()
            if respuesta in respuestas_aceptadas:
                respuesta = respuestas_aceptadas[respuesta]
                break
            else:
                print("Por favor, responda con 'sí' o 'no'.")

        if respuesta == respuesta_correcta:
            puntaje += 1
            print("¡Correcto!\n")
        else:
            print("Incorrecto.\n")

    print(f"Has obtenido {puntaje} respuestas correctas de {len(preguntas)}.")

# main
cuestionario_segunda_guerra_mundial()
