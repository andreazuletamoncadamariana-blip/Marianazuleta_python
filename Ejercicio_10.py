pares = 0
for i in range(5):
    n = int(input("Ingrese un número entero: "))
    if n % 2 == 0: # El residuo de dividir entre 2 debe ser 0
        pares += 1
print("Cantidad de pares:", pares)
