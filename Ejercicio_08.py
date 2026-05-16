total = 0
for i in range(5):
    n = float(input(f"Ingrese el número {i+1}: "))
    total += n
promedio = total / 5 # Divide la suma entre la cantidad de datos
print("El promedio es:", promedio)
