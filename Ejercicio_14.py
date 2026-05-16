suma_notas = 0
for i in range(5):
    nota = float(input(f"Ingrese la nota {i+1}: "))
    suma_notas += nota

promedio = suma_notas / 5
print(f"Tu promedio es: {promedio}")

if promedio >= 3.0: # Asumiendo que 3.0 es la nota mínima para aprobar
    print("Estado: Aprobado")
else:
    print("Estado: Reprobado")
    