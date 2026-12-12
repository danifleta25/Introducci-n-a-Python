
import datetime
import os
import time

def limpiar_pantalla():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

print("Reloj Dijital en tiempo real")
print("Presiona Ctrl + C para detener \n")

try:
    while True:
        #Obtener hora actual y formatearla
        ahora = datetime.datetime.now().strftime("%H:%M:%S")
        fecha = datetime.datetime.now().strftime("%A, %d de %B de %Y")

        limpiar_pantalla()

        print("╔" + "═" * 30 + "╗")
        print("║" + "RELOJ DIGITAL".center(30) + "║")
        print("╠" + "═" * 30 + "╣")
        print("║" + f"{ahora}".center(30) + "║")
        print("╚" + "═" * 30 + "╝\n")
        print(f"{fecha}".center(32))

        time.sleep(1)


except KeyboardInterrupt:
    limpiar_pantalla()
    print("\nPrograma finalizado")