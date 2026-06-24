from write import buy_invoice, sell_invoice
from read import write_stock_data

def validate_name(name):
    # Use split() to check if name contains only alphabetic characters
    name_parts = name.split()
    return all(part.isalpha() for part in name_parts)

def validate_phone(phone):
    # Extract digits using split() approach
    digits = []
    for char in phone:
        if char.isdigit():
            digits.append(char)
    phone_num = ''.join(digits)
    return len(phone_num) == 10 and phone_num.isdigit()

def validate_address(address):
    # Use split() to check if address has at least one word
    return len(address.split()) > 0

def get_valid_input(prompt, validate_func, error_msg):
    while True:
        value = input(prompt)
        if validate_func(value):
            return value
        print(error_msg)

def display_inventory(inventory):
    print("\nAvailable Products:")
    print("-" * 80)
    print(f"{'ID':<3} {'Name':<20} {'Brand':<15} {'Stock':<7} {'Price':<8} {'Origin':<10}")
    print("-" * 80)
    for item in inventory:
        print(f"{item[0]:<3} {item[1]:<20} {item[2]:<15} {item[3]:<7} Rs.{item[4]:<7.2f} {item[5]:<10}")
    print("-" * 80)

def show_product_details(inventory, prod_id):
    """Display product details for a specific ID"""
    for product in inventory:
        if product[0] == prod_id:
            print(f"\nProduct Details:")
            print(f"Name: {product[1]}")
            print(f"Brand: {product[2]}")
            print(f"Available Quantity: {product[3]}")
            print(f"Price: Rs.{product[4]:.2f}")
            print(f"Origin: {product[5]}")
            return product
    print("Product not found!")
    return None

def calculate_discount(origin, quantity):
    """Calculate discount based on origin and quantity"""
    if quantity > 5:
        # Use split() to handle case-insensitive comparison
        origin_lower = origin.split()[0].lower() if origin.split() else ""
        if origin_lower == "domestic":
            return 5.0
        else:
            return 7.0
    return 0.0

def buy_object(inventory, file_path):
    
    display_inventory(inventory)

    print("\n" + "=" * 50)
    print("                SUPPLIER INFORMATION")
    print("=" * 50)
    
    supplier_name = get_valid_input("Enter supplier name: ", validate_name, "Invalid name!")
    supplier_address = get_valid_input("Enter supplier address: ", validate_address, "Invalid address!")
    supplier_phone = get_valid_input("Enter supplier phone (10 digits): ", validate_phone, "Invalid phone!")

    products = []
    quantities = []
    
    while True:
        try:
            print("\n" + "=" * 50)
            print("                  ITEM SELECTION")
            print("=" * 50)
            
            prod_id = int(input("\nEnter Product ID to buy (0 to finish): "))
            if prod_id == 0:
                break
                
            product = show_product_details(inventory, prod_id)
            if not product:
                continue
                
            quantity = int(input("Enter quantity: "))
            if quantity <= 0:
                print("Quantity must be positive!")
                continue
                
            products.append(product)
            quantities.append(quantity)
            
            # Ask if user wants to add more products
            more = input("Add another product? (y/n): ").lower()
            if more != 'y':
                break
                
        except ValueError:
            print("Enter valid numbers!")
            continue

    if not products:
        print("No products selected!")
        return

    # Update inventory and create transaction
    transaction = {
        "type": "purchase",
        "supplier_name": supplier_name,
        "supplier_address": supplier_address,
        "supplier_phone": supplier_phone,
        "products": products,
        "quantities": quantities
    }
    
    # Update stock
    for i, product in enumerate(products):
        for inv_product in inventory:
            if inv_product[0] == product[0]:
                inv_product[3] += quantities[i]
    
    write_stock_data(inventory, file_path)
    buy_invoice(transaction)

def sell_object(inventory, file_path):
    
    display_inventory(inventory)
    
    print("\n" + "=" * 50)
    print("                CUSTOMER INFORMATION")
    print("=" * 50)
    
    customer_name = get_valid_input("Enter customer name: ", validate_name, "Invalid name!")
    customer_address = get_valid_input("Enter customer address: ", validate_address, "Invalid address!")
    customer_phone = get_valid_input("Enter customer phone (10 digits): ", validate_phone, "Invalid phone!")

    products = []
    quantities = []
    discounts = []
    
    while True:
        try:
            print("\n" + "=" * 50)
            print("                  ITEM SELECTION")
            print("=" * 50)
            
            prod_id = int(input("\nEnter Product ID to sell (0 to finish): "))
            if prod_id == 0:
                break
                
            product = show_product_details(inventory, prod_id)
            if not product:
                continue
                
            quantity = int(input("Enter quantity: "))
            if quantity <= 0:
                print("Quantity must be positive!")
                continue
                
            if product[3] < quantity:
                print(f"Not enough stock! Available = {product[3]}")
                continue
                
            # Calculate discount based on origin and quantity
            discount = calculate_discount(product[5], quantity)
            print(f"Discount applied: {discount}%")
            
            products.append(product)
            quantities.append(quantity)
            discounts.append(discount)
            
            # Ask if user wants to add more products
            more = input("Add another product? (y/n): ").lower()
            if more != 'y':
                break
                
        except ValueError:
            print("Enter valid numbers!")
            continue

    if not products:
        print("No products selected!")
        return

    # Update inventory and create transaction
    transaction = {
        "type": "sale",
        "customer_name": customer_name,
        "customer_address": customer_address,
        "customer_phone": customer_phone,
        "products": products,
        "quantities": quantities,
        "discounts": discounts,
        "shipping": 100.00  # Fixed shipping amount
    }
    
    # Update stock
    for i, product in enumerate(products):
        for inv_product in inventory:
            if inv_product[0] == product[0]:
                inv_product[3] -= quantities[i]
    
    write_stock_data(inventory, file_path)
    sell_invoice(transaction)
