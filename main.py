DB = "products.txt"


def upload_products():
    lista_products = []
    try:
        with open(DB, "r") as f:
            for line in f:
               
                line = line.strip() 
                if len(line) > 0:
          
                    parts = line.split(",") 
                    
                    if len(parts) == 5:
                        prod = {"name": parts[0], "price": int(parts[1]), "author": parts[2], "category": parts[3], "stock" : int(parts[4])}
                        lista_products.append(prod)
    except FileNotFoundError:
        return []
    
    return lista_products

def save_everything(list_products):
    with open(DB, "w") as f:
        for p in list_products:
            
            f.write(f"{p['name']},{p['price']},{p['author']},{p['category']},{p['stock']}\n")



def add():
    name = input("Producto: ")
    if ","in name:
        print("Error el nombre no puede llevar comas")
        return
    price = input("Precio: ")
    author = input("autor: ")
    category = input("categoria: ")
    stock = input("Cantidad en stock: ")

    if "," in name:
        print("Error: El nombre no puede llevar comas.")
        return

    
    with open(DB, "a") as f:
        f.write(f"{name},{price},{author},{category},{stock}\n")
    print(" Guardado.")

def ver_y_sumar():
    products = upload_products()
    print("\n--- INVENTARIO ---")
    
    total_value = 0
    for i, p in enumerate(products):
        lot_value = p['price'] * p['stock']
        print(f"{i}. titulo: {p['name']}/ autor: {p['author']} / categoria: {p['category']}")
        print(f"{i}. ${p['price']} Disponible: {p['stock']}")
        total_value += lot_value
    
    print("-------------------")
    print(f" VALOR TOTAL EN BODEGA: ${total_value}")

def delete():
    products = upload_products()
    if not products:
        print("Nada que borrar.")
        return

    ver_y_sumar()
    try:
        index = int(input("\nNúmero a borrar: "))
        if 0 <= index < len(products):
            removed = products.pop(index)
            save_everything(products) 
            print(f"{removed ['name']} eliminado.")
        else:
            print(" Número incorrecto.")
    except ValueError:
        print(" Debes poner un número.")

def buy():
    products = upload_products()
    if not products:
         print("No hay inventario para vender.")
         return
    ver_y_sumar()
    print("\n--- REALIZAR VENTA ---")
    try:
        index = int(input("Numero del producto a vender: "))

        if 0 <= index < len(products):
            prod = products[index]
            print(f"Seleccionaste: {prod['name']} (precio: ${prod['price']})")
            print(f"Stock disponible: {prod['stock']}")

            x = int(input("Cantidad a llevar: "))

            if x <= 0:
                print("La cantidad debe ser mayor a 0. ")
                return
            if x <= prod['stock']:
                prod['stock'] -= x
                total_to_pay = x * prod['price']
                save_everything(products)
                print(f"\n ¡Venta exitosa!")
                print(f" Total a cobrar: ${total_to_pay}")
                print(f" Nuevo stock de {prod['name']}: {prod['stock']}")
            else:
                print(f" Error: No hay suficiente stock. Solo quedan {prod['stock']}.")
        else:
            print(" Número de producto incorrecto.")
    except ValueError:
           print(" Error: Debes ingresar números válidos.")



def menu():
    while True:
        print("\n1. Agregar Producto")
        print("2. Ver Inventario y Total")
        print("3. Borrar Producto")
        print("4. comprar")
        print("5. salir")
        op = input(">> ")
        
        if op == "1": add()
        elif op == "2": ver_y_sumar()
        elif op == "3": delete()
        elif op == "4": buy()
        elif op == "5": break
        else:
            print("Opcion no valida")


menu()

