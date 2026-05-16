menor = float('inf') # Inicializa con el valor más alto posible
for i in range(10):
    n = float(input(f"Ingrese el número {i+1}: "))
    if n < menor: # Si el actual es más pequeño que el guardado
        menor = n # Se actualiza el nuevo menor
print("El número menor es:", menor)