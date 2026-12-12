
def sumar(a, b):
    if not(isinstance(a, (int, float)) and isinstance(b, (int, float))):
        raise TypeError ("Error: Tipo de dato no valido")
    return a + b

def restar(a, b):
    if not(isinstance(a, (int, float)) and isinstance(b, (int, float))):
        raise TypeError ("Error: Tipo de dato no valido")
    return a - b

def multiplicar(a, b):
    if not(isinstance(a, (int, float)) and isinstance(b, (int, float))):
        raise TypeError ("Error: Tipo de dato no valido")
    return a * b

def dividir(a, b):
    if not(isinstance(a, (int, float)) and isinstance(b, (int, float))):
        raise TypeError ("Error: Tipo de dato no valido")
    if b == 0:
        raise ZeroDivisionError ("Error: No es posible dividir por cero")
    return a / b