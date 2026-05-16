num = int(input("Ingrese el número para ver su tabla: "))
for i in range(1, 11):
    resultado = num * i # Multiplica el número por el contador
    print(f"{num} x {i} = {resultado}") # Muestra la operación
    