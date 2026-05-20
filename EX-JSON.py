print("\n")

import json

def Aff():
    with open("produits.json", "r") as file:
        produits = json.load(file)
    print("\nAvailable Products :\n")
    for i, j in produits.items():
        print(f"Product N° : {i}\n-{j['name']}\n-Price: {j['price']} DH\n-Stock: {j['stock']}\n")

def add_to_cart():
    with open("produits.json", "r") as file:
        produits = json.load(file)
    with open("cart.json", "r") as file:
        cart = json.load(file)
    n_prd = input("\nEnter product N° :")
    if n_prd in produits:
        nb_prd = int(input(f"\nHow many {produits[n_prd]['name']} do you want? : "))
        if produits[n_prd]['stock'] >= nb_prd:
            if n_prd in cart:
                cart[n_prd]['stock'] += nb_prd
            else:
                cart[n_prd] = {
                    "name": produits[n_prd]["name"],
                    "price": produits[n_prd]["price"],
                    "stock": nb_prd
                }
            produits[n_prd]['stock'] -= nb_prd
        
            with open("produits.json", "w") as file:
                json.dump(produits, file, indent=4)
            with open("cart.json", "w") as file:
                json.dump(cart, file, indent=4)
            
            print("\nProduct was added to cart.\n")
        else:
            print("\nSorry we dont have this much :( .\n")
    else:
        print("\nProduct does not exist.\n")

def show():
    with open("cart.json", "r") as file:
        cart = json.load(file)
    print("\nProducts in your Cart :\n")
    total = 0
    for i, j in cart.items():
        cart = j['price'] * j['stock']
        total += cart
        print(f"-{j['name']} x {j['stock']} pieces\n-Price : {cart} DH\n")
    print(f"Total price is : {total} DH\n")

def delete():
    with open("produits.json", "r") as file:
        produits = json.load(file)
    with open("cart.json", "r") as file:
        cart = json.load(file)
    n_prd = input("\nEnter product N° to remove it :")
    produits[n_prd]['stock'] += cart[n_prd]['stock']
    del cart[n_prd]
    with open("produits.json", "w") as file:
        json.dump(produits, file, indent=4)
    with open("cart.json", "w") as file:
        json.dump(cart, file, indent=4)
    print("\nThe product has been removed from cart.\n")

def add_product():
    with open("produits.json", "r") as file:
        products = json.load(file)
    n_prd = input("\nEnter new product N°:")
    name = input("Enter product name: ")
    price = int(input("Enter product price (DH): "))
    stock = int(input("Enter product quantity: "))
    products[n_prd] = {
        "name": name,
        "price": price,
        "stock": stock
    }
    with open("produits.json", "w") as file:
        json.dump(products, file, indent=4)
    print("Product added to the store.\n")

def delete_product():
    with open("produits.json", "r") as file:
        products = json.load(file)
    n_prd = input("\nEnter product N°:")
    del products[n_prd]
    with open("produits.json", "w") as file:
        json.dump(products, file, indent=4)
    print("\nProduct has been deleted from the store.\n")

def modify_product():
    with open("produits.json", "r") as file:
        products = json.load(file)
    n_prd = input("\nEnter product N°:")
    name = input(f"\nEnter the new name ({products[n_prd]['name']}):")
    price = float(input(f"Enter the new price ({products[n_prd]['price']}) DH:"))
    stock = int(input(f"Enter the new quantity ({products[n_prd]['stock']}):"))
    products[n_prd]['name'] = name
    products[n_prd]['price'] = price
    products[n_prd]['stock'] = stock
    with open("produits.json", "w") as file:
        json.dump(products, file, indent=4)
    print("\nProduct details has been updated.\n")

def Admin():
    print("\n========== Admin Menu ==========")
    print("1. Add product.")
    print("2. Delete product.")
    print("3. Mpdify product.")
    print("4. Exit.")
    print("================================\n")
    while True:
        b = input("chosse your option (1-4):")
        if b == "1":
            add_product()
        elif b == "2":
            delete_product()
        elif b == "3":
            modify_product()
        else:
            print("\nGOOD BEY!.\n")
            break

def menu():
    while True:
        a = input("Choose your option (1-5):")
        if a == "121210":
            Admin()
        elif a == "1":
            Aff()
        elif a == "2":
            add_to_cart()
        elif a == "3":
            show()
        elif a == "4":
            delete()
        elif a == "5":
            print("\nThank you for shopping with us! Goodbye.\n")
            break
        else:
            print("\nPlease choose between 1 and 5.\n")
print("\n=========== Welcome to our market ==========")
print("1. See our products.")
print("2. Add to cart.")
print("3. Show your cart.")
print("4. Remove a product from your cart.")
print("5. Exit program.")
print("============================================")

menu()
