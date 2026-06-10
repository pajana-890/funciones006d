#funciones
def datosproducto(nombre,stock,precio):
    print("==============")
    print(F"nombre del producto:  {nombre}")
    print(F"stock del producto:  {stock}")
    print(F"precio del producto:  {precio}")
    print("===============")

#codigo principal
nombre  = input("ingrese el nombre del producto: ")
while True:
    try:
        stock  = input("ingrese el stock del producto:") 
        if stock <= 0:
            print("debe ser un entero positivo")
        else:
            break
    except ValueError:
        print("debe escribir numeros")
while True:
    try:
        precio = input("ingrese el precio del producto: ")
        if precio <= 0:
            print("debe ser un entero positivo")
        else:
            break
    except ValueError:
        print("ingrese un precio valido")

#llamar a la funcion
datosproducto(nombre, stock, precio)#se deben enviar los parametros en el orden exacto que las declare al crear la funcion

