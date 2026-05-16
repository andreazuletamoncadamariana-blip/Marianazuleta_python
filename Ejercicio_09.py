positivos = 0
for i in range(5):
    n = float(input("Ingrese un número: "))
    if n > 0: # Verifica si el número es mayor a cero
        positivos += 1 # Incrementa el contador si es cierto
print("Cantidad de positivos:", positivos)
