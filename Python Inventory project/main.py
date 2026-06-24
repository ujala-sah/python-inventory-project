from read import read_stock_data
from operation import display_inventory, buy_object, sell_object

FILE_PATH = "shoes_data.txt"

def main():
    print("=" * 70)
    print("                         SHOES HEAVEN STORE")
    
    print("                          UJALA KUMARI SAH")
    print("=" * 70)
    inventory = read_stock_data(FILE_PATH)
    while True:
        
        print("\n" + "=" * 40)
        print("              MAIN MENU")
        print("=" * 40)
        print("1. View Current Inventory")
        print("2. Sell shoes to customer")
        print("3. Purchase shoes from supplier")
        print("4. Exit")
        print("-" * 40)
        
        try:
            choice = int(input("Select option (1-4): "))
            if choice == 1:
                print("\n" + "=" * 70)
                print("                      CURRENT INVENTORY")
                print("=" * 70)
                display_inventory(inventory)
            elif choice == 2:
                print("\n" + "=" * 70)
                print("                   SELL SHOES TO CUSTOMER")
                print("=" * 70)
                sell_object(inventory, FILE_PATH)
            elif choice == 3:
                print("\n" + "=" * 70)
                print("                       PURCHASE SHOES FROM SUPPLIER")
                print("=" * 70)
                buy_object(inventory, FILE_PATH)
            elif choice == 4:
                print("\n" + "=" * 70)
                print("        Thank you for using Shoes Heaven Store System!")
                print("                      Have a great day! ")
                print("=" * 70)
                break
            else:
                print(" Invalid option! Please enter a number between 1-4.")
        except ValueError:
            print(" Error: Please enter a numeric value only!")
        except KeyboardInterrupt:
            print("\n\n Program interrupted by user.")
            print(" Goodbye!")
            break
if __name__ == "__main__":
    main()
