def calcular(precio1,pecio2,precio3):
    subtotal = (precio1+pecio2+precio3)
    return subtotal 
print (f"La venta: ")
def calcular_Iva(subtotal):
   iva = subtotal  * 0.16
   return iva
def ventaTotal(subtotal,iva):
    total = subtotal + iva
    return total

subtotal = calcular (100, 200 ,300)
iva = calcular_Iva(subtotal)
total = ventaTotal(subtotal,iva)
print("VENTA SIN IVA: $, subtotal")
print("IVA: (16%): $", iva)
print("VENTA TOTAL MAS EL IVA: $", total)