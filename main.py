from funciones import *

productos = {
    
'8475HD': ["HP", 15.6, '8GB', 'DD', '1T', 'Intel Core i5', 'Nvidia GTX1050'], 
'2175HD': ['lenovo', 14,'4GB', 'SSD', '512GB', 'Intel Core i5', "Nvidia GTX1050"], 
'JjfFHD': ['Asus', 14, '16GB', 'SSD', '256GB', 'Intel Core i7', 'Nvidia RTX2080Ti'], 
'fgdxFHD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i3', 'integrada'], 
'GF75HD': ['Asus', 15.6, '8GB', 'DD', '1T', 'Intel Core i7', 'Nvidia GTX1050'], 
'123FHD': ['lenovo', 14, '6GB', 'DD', '1T', 'AMD Ryzen 5', 'integrada'], 
'342FHD': ['lenovo', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 7', 'Nvidia GTX1050'], 
'UWU131HD': ['Dell', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 3', 'Nvidia GTX1050'], 
    
}

stock = {
        '8475HD': [387990, 10], '2175HD': [327990, 4], 'JjfFHD': [424990, 1], 
        'fgdxFHD': [664990, 21], '123FHD': [290890, 32], '342FHD': [444990, 7], 
        'GF75HD': [749990, 2], 'UWU131HD': [349990, 1], 'FS1230HD': [249990, 0],
} 


while True:
    try:
        print("*** MENU PRINCIPAL ***")
        print("1. Stock marca")
        print("2. Busqueda por precio")
        print("3. Actualizar precio")
        print("4. Salir")
        op = int(input(""))

        if op == 1:

            stock_marca(productos, stock)

        elif op == 2:

            busquedaPrecio(productos)

        elif op == 3:

            actualizarPrecio(productos)

        elif op == 4:

            print("Saliendo del sistema....")
            break

    except (ValueError, TabError):
        print("Error: Caracter invalido")

    

