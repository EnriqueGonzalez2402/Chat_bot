import json
import os

# archivo donde el bot guarda su memoria
archivo_memoria = "memoria_bot.json"

# cargar memoria si existe
if os.path.exists(archivo_memoria):
    with open(archivo_memoria, "r") as f:
        memoria = json.load(f)
else:
    memoria = {}

print("🤖 Chatbot iniciado")
print("Escribe 'salir' para terminar\n")

while True:

    pregunta = input("Tú: ").lower()

    if pregunta == "salir":
        break

    if pregunta in memoria:
        print("Bot🤖:", memoria[pregunta])

    else:
        print("Bot🤖: No sé responder eso 🤔")
        respuesta = input("¿Qué debería responder? ")

        memoria[pregunta] = respuesta

        with open(archivo_memoria, "w") as f:
            json.dump(memoria, f)

        print("Bot: ¡Gracias! Aprendí algo nuevo merequetengue 🧠")