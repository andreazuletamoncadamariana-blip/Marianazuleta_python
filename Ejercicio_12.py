mayor = float('-inf') # Inicializa con el valor más pequeño posible
for i in range(10):
    n = float(input(f"Ingrese el número {i+1}: "))
    if n > mayor: # Si el actual es más grande que el guardado
        mayor = n # Se actualiza el nuevo mayor
print("El número mayor es:", mayor)
