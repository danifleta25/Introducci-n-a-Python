def crear_tabla():
    try:
        n = int(input("Introduce un numero entero entre 1 y 10: "))
    except ValueError:
        print("Error: debes introducir un numero valido")
        return

    if not (1 <= n <= 10):
        print("Error: debes introducir un numero entre 1 y 10")
        return

    nombre_fichero = f"tabla-{n}.txt"

    with open(nombre_fichero, "w", encoding="utf-8") as fichero:
        for i in range(1, 11):
            fichero.write(f"{n} x {i} = {n * i}\n")
    print("fichero creado correctamente")


def mostrar_linea_tabla():
    try:
        n = int(input("Introduce un numero entero \"n\"entre 1 y 10: "))
        m = int(input("Introduce un numero entero \"m\"entre 1 y 10: "))
    except ValueError:
        print("Error: debes introducir un numero valido")
        return

    if not (1 <= n <= 10):
        print("Error: debes introducir un numero entre 1 y 10")
        return
    nombre_fichero = f"tabla-{n}.txt"
    try:
        with open(nombre_fichero, "r", encoding="utf-8") as fichero:
            lineas = fichero.readlines()
            if m <= len(lineas):
                print(lineas[m - 1].strip())
            else:
                print(f"El fichero no tiene tantas lineas, solamente tiene {len(lineas)}")
    except FileNotFoundError:
        print("Error: no se ha encontrado el fichero")


crear_tabla()
mostrar_linea_tabla()
