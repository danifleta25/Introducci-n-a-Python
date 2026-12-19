

n = input("Introduce un numero entre el 1 y el 10: ")

fichero = f"tabla-{n}.txt"
with open(fichero, "w") as f:
    try:
        for i in range (1, 11):
            f.write(f"{n} x {i} = {n*i}\n")
            f.close()
    except FileNotFoundError:
        print("Error: no se puede crear el fichero")





