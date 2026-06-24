import random
from datetime import datetime

def display_invoice(transaction):
    print("\n" + "=" * 60)
    print("               SHOES HEAVEN STORE\n")
    print("  Kamalpokhari, Kathmandu | Phone: 9813255710")
    print("                UJALA KUMARI SAH")
    print("=" * 60)
    
    if transaction['type'] == "sale":
        print("                 SALES INVOICE")
    else:
        print("                 PURCHASE INVOICE")
        
    print("=" * 60)
    
    if transaction['type'] == "sale":
        print(f"Customer Name: {transaction['customer_name']}")
        # Split phone number to format it properly
        phone_parts = transaction['customer_phone'].split()
        formatted_phone = "+977-" + "".join(phone_parts) if phone_parts else "+977-"
        print(f"Phone Number: {formatted_phone}")
        print(f"Address: {transaction['customer_address']}")
    else:
        print(f"Supplier Name: {transaction['supplier_name']}")
        # Split phone number to format it properly
        phone_parts = transaction['supplier_phone'].split()
        formatted_phone = "+977-" + "".join(phone_parts) if phone_parts else "+977-"
        print(f"Phone Number: {formatted_phone}")
        print(f"Address: {transaction['supplier_address']}")
    
    print(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Generate invoice number using split
    inv_prefix = "SALES" if transaction['type'] == "sale" else "PURCH"
    inv_num = str(random.randint(1, 9999)).zfill(4)
    inv_no = f"{inv_prefix}-{inv_num}"
    
    print(f"Invoice No: {inv_no}")
    print("-" * 60)
    
    # Table header
    print(f"{'Item':<10} {'Brand':<8} {'Qty':<5} {'Rate(Rs)':<12} {'Discount':<10} {'Amount(Rs)':<14}")
    print("-" * 60)
    
    total_subtotal = 0
    total_discount = 0
    
    # Product details
    for i, prod in enumerate(transaction['products']):
        quantity = transaction['quantities'][i]
        rate = float(prod[4])
        
        # Get discount from transaction
        discount_percent = transaction.get('discounts', [0])[i] if transaction['type'] == "sale" else 0
        discount_amount = (rate * quantity) * (discount_percent / 100)
        amount = (rate * quantity) - discount_amount
        
        total_subtotal += rate * quantity
        total_discount += discount_amount
        
        print(f"{prod[1]:<10} {prod[2]:<8} {quantity:<5} Rs.{rate:<10.2f} {discount_percent}%{'':<5} Rs.{amount:<12.2f}")
    
    print("-" * 60)
    
    # Calculations
    vat = (total_subtotal - total_discount) * 0.13  # 13% VAT
    
    # Get shipping from transaction
    shipping_cost = transaction.get('shipping', 0.00)
    grand_total = (total_subtotal - total_discount) + vat + shipping_cost
    
    print(f"Subtotal: Rs.{total_subtotal:.2f}")
    print(f"Total Discount: Rs.{total_discount:.2f}")
    print(f"VAT (13%): Rs.{vat:.2f}")
    print(f"Shipping Cost: Rs.{shipping_cost:.2f}")
    print("-" * 60 + "\n")
    print(f"GRAND TOTAL: Rs.{grand_total:.2f}")
    print("-" * 60 + "\n")
    print("               Thank you for your business!\n")
    print("               Visit us again for great deals!\n")
    print("=" * 60 + "\n")

def buy_invoice(transaction):
    """Generate purchase invoice file and display"""
    display_invoice(transaction)
    
    # Generate filename using split
    inv_prefix = "PURCH"
    inv_num = str(random.randint(1, 9999)).zfill(4)
    inv_no = f"{inv_prefix}-{inv_num}"
    filename_parts = inv_no.split("-")
    filename = f"purchase_invoice_{filename_parts[1]}.txt"
    
    with open(filename, "w") as file:
        file.write("               SHOES HEAVEN STORE\n")
        file.write("  Kamalpokhari, Kathmandu | Phone: 9813255710\n")
        file.write("                UJALA KUMARI SAH\n")
        file.write("-" * 60 + "\n")
        file.write("                PURCHASE INVOICE\n\n")
        file.write("-" * 60 + "\n")
        
        file.write(f"Supplier Name: {transaction['supplier_name']}\n")
        # Split phone number to format it properly
        phone_parts = transaction['supplier_phone'].split()
        formatted_phone = "+977-" + "".join(phone_parts) if phone_parts else "+977-"
        file.write(f"Phone Number: {formatted_phone}\n")
        file.write(f"Address: {transaction['supplier_address']}\n")
        file.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write(f"Invoice No: {inv_no}\n\n")
        
        file.write("-" * 60 + "\n")
        file.write(f"{'Item':<10} {'Brand':<8} {'Qty':<5} {'Rate(Rs)':<12} {'Amount(Rs)':<14}\n")
        file.write("-" * 60 + "\n")
        
        total_amount = 0
        for i, prod in enumerate(transaction['products']):
            quantity = transaction['quantities'][i]
            rate = float(prod[4])
            amount = rate * quantity
            total_amount += amount
            
            file.write(f"{prod[1]:<10} {prod[2]:<8} {quantity:<5} Rs.{rate:<10.2f} Rs.{amount:<12.2f}\n")
        
        file.write("-" * 60 + "\n")
        file.write(f"Total Amount: Rs.{total_amount:.2f}\n")
        file.write("-" * 60 + "\n")
        file.write("Thank you for your business!\n")
    
    print(f"Invoice saved as {filename}")

def sell_invoice(transaction):
    """Generate sales invoice file and display"""
    display_invoice(transaction)
    
    # Generate filename using split
    inv_prefix = "SALES"
    inv_num = str(random.randint(1, 9999)).zfill(4)
    inv_no = f"{inv_prefix}-{inv_num}"
    filename_parts = inv_no.split("-")
    filename = f"sales_invoice_{filename_parts[1]}.txt"
    
    with open(filename, "w") as file:
        file.write("-" * 60 + "\n")
        file.write("               SHOES HEAVEN STORE\n")
        file.write("  Kamalpokhari, Kathmandu | Phone: 9813255710\n")
        file.write("                UJALA KUMARI SAH\n")
        file.write("-" * 60 + "\n")
        file.write("                SALES INVOICE\n\n")
        file.write("-" * 60 + "\n")
        
        file.write(f"Customer Name: {transaction['customer_name']}\n")
        
        # Split phone number to format it properly
        phone_parts = transaction['customer_phone'].split()
        formatted_phone = "+977-" + "".join(phone_parts) if phone_parts else "+977-"
        file.write(f"Phone Number: {formatted_phone}\n")
        file.write(f"Address: {transaction['customer_address']}\n")
        file.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        file.write(f"Invoice No: {inv_no}\n\n")
        
        file.write("-" * 60 + "\n")
        file.write(f"{'Item':<10} {'Brand':<8} {'Qty':<5} {'Rate(Rs)':<12} {'Discount':<10} {'Amount(Rs)':<14}\n")
        file.write("-" * 60 + "\n")
        
        total_subtotal = 0
        total_discount = 0
        
        for i, prod in enumerate(transaction['products']):
            quantity = transaction['quantities'][i]
            rate = float(prod[4])
            discount_percent = transaction['discounts'][i]
            discount_amount = (rate * quantity) * (discount_percent / 100)
            amount = (rate * quantity) - discount_amount
            
            total_subtotal += rate * quantity
            total_discount += discount_amount
            
            file.write(f"{prod[1]:<10} {prod[2]:<8} {quantity:<5} Rs.{rate:<10.2f} {discount_percent}%{'':<5} Rs.{amount:<12.2f}\n")
        
        file.write("-" * 60 + "\n")
        
        vat = (total_subtotal - total_discount) * 0.13
        shipping_cost = transaction.get('shipping', 100.00)
        grand_total = (total_subtotal - total_discount) + vat + shipping_cost
        
        file.write(f"Subtotal: Rs.{total_subtotal:.2f}\n")
        file.write(f"Total Discount: Rs.{total_discount:.2f}\n")
        file.write(f"VAT (13%): Rs.{vat:.2f}\n")
        file.write(f"Shipping Cost: Rs.{shipping_cost:.2f}\n")
        file.write("-" * 60 + "\n")
        file.write(f"GRAND TOTAL: Rs.{grand_total:.2f}\n")
        file.write("-" * 60 + "\n")
        file.write("               Thank you for your business!\n")
        file.write("               Visit us again for great deals!\n")
    
    print(f"Invoice saved as {filename}")
