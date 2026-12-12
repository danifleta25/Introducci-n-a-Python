
import operaciones as op

a, b, c, d = (10, 5, 0, "Hola")


print("{} + {} = {}".format(a, b, op.sumar(a, b)))
print("{} - {} = {}".format(b, d, op.restar(b, d)))
print("{} * {} = {}".format(b, b, op.multiplicar(b, b)))
print("{} / {} = {}".format(a, c, op.dividir(a, c)))