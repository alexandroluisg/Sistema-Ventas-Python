#ACA ES DONDE SOLICITO LOS DATOS AL USUARIO
print("SISTEMA_DE_VENTAS")
print("Ingrese los siguientes datos para realizar la venta:")
nombre_cliente = input("Nombre del cliente: ")
nombre_producto = input("Nombre del producto: ")
precio_producto = float(input("Precio del producto: "))
cantidad_producto = int(input("Cantidad del producto: "))


#CONSTANTES UTILIZADAS EN LOS CALCULOS
IVA = 0.16
DESCUENTO = 0.10

#CALCULOS DE LA VENTA
subtotal = precio_producto * cantidad_producto
descuento = subtotal * DESCUENTO
iva = subtotal * IVA
total_venta = subtotal + iva - descuento


#ACA MUESTRO EL TICKET DE VENTA
print("\n===================================")
print("\nTICKET DE VENTA")
print("===================================")
print(f"Cliente: {nombre_cliente}")
print(f"Producto: {nombre_producto}")
print(f"Precio unitario: ${precio_producto:.2f}")
print(f"Cantidad: {cantidad_producto}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Descuento: ${descuento:.2f}")
print(f"IVA: ${iva:.2f}")
print(f"Total a pagar: ${total_venta:.2f}")
print("===================================")
print("¡Gracias por su compra!")
print("===================================")

# ACA MUESTRO EL TIPO DE DATO DE ALGUNAS VARIABLES
print("\nTIPOS DE DATOS")
print(f"nombre_cliente: {type(nombre_cliente)}")#Tipo str
print(f"precio_producto: {type(precio_producto)}")#Tipo float
print(f"cantidad_producto: {type(cantidad_producto)}")#Tipo int