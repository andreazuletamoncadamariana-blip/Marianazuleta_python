total_compra = 0
for i in range(5):
    precio = float(input(f"Precio del producto {i+1}: "))
    total_compra += precio # Suma el precio al carrito
print(f"El total a pagar por los 5 productos es: ${total_compra}")
