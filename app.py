import sys

args = sys.argv

operacion = args[1]
num1 = float(args[2])
num2 = float(args[3])

if operacion == "sumar":
    resultado = num1 + num2
elif operacion == "restar":
    resultado = num1 - num2
elif operacion == "multiplicar":
    resultado = num1 * num2
elif operacion == "dividir":
    resultado = num1 / num2
else:
    resultado = "Operación no válida"

print("Resultado:", resultado)