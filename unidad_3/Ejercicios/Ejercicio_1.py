#Solicitamos el dato cliente
cliente = input("Nombre:").strip()
#Solicitamos el dato cantidad
cantidad=int(input("Cantidad:"))
#Solicitamos el dato precio
precio=float(input("Precio por unidad:"))
#calcular el subtotal
subtotal=precio*cantidad
#Mostramos el subtotal
print(f"{cliente}|subtotal|{subtotal:.2f}")