def productosexisten(productos, stock):
    try:
        modelo = input("")
        marca = input("")
        pantalla = input("")
        stocks = input("")
        RAM = input("")
        disco = input("")
        GB = input("")
        procesador = input("")
        video = input("")
        precio = input("")

        listaProdutos = {modelo: [marca, pantalla, RAM, disco, GB, procesador, video] }
        claves = {modelo: [precio, stocks] }
        productos[modelo] = listaProdutos
        stock[stocks] = claves

    except (ValueError, TabError):
        print("")
        return productos

def stock_marca(productos, stock):
    try:
        buscarModelo = input("ingrese modelo a consultar: ").lower().upper()
        
        encontrdo = False
        if buscarModelo in productos[0]: 
            datos = stock[buscarModelo]
            print(f"el stock es: {datos[1]}")
            encontrdo = True
            return productos, stock
        
        if not encontrdo:
            print("No existe ese producto en el sistema")
            return productos, stock

    except (ValueError, TabError):
        print("Error: Caracter invalido")
        return productos
def busquedaPrecio(stock):
    try:
        montoMinimo = int(input("ingrese un precio minimo: "))
        montoMaximo = int(input("ingrese un monto maximo: "))
        encontrado = False

        if montoMinimo in stock and stock > 0:
            if montoMinimo in range(montoMaximo):
                print(f"los modelos encontrados de acuerdo a lo solicitado son: {stock}")
                encontrado = True

            if not encontrado:
                print("no hay productos con esas caracteristicas")
            
        else:
            print("no existe stock del producto")
            return stock
    except (ValueError, TabError):
        print("Error: Caracter invalido")
        return stock
    
def actualizarPrecio(productos, stock):
    try:
        precioActualizar = int(input("ingrese modelo que desea actualizar: "))
        if precioActualizar in productos and stock[1] > 0:
            print("")

        else:
            print("no existe ese produto en el sistema")
            return productos
    except (ValueError, TabError):
        print("Error: caracter invalido")
        return productos




