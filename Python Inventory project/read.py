def read_stock_data(file_path):
    """Read stock data with proper type conversion"""
    inventory = []
    try:
        with open(file_path, "r") as file:
            for line in file:
                # Skip empty lines using split() instead of strip()
                if len(line.split()) == 0:
                    continue
                    
                fields = line.split(",")
                
                # Ensure we have exactly 6 fields
                if len(fields) != 6:
                    print(f"Skipping invalid line: {line}")
                    continue
                
                # Convert appropriate fields
                try:
                    fields[0] = int(fields[0])  # ID
                    fields[3] = int(fields[3])  # Stock
                    fields[4] = float(fields[4])  # Price
                    inventory.append(fields)
                except ValueError as e:
                    print(f"Error converting data types in line: {line}. Error: {e}")
                    continue
                    
        return inventory
    except FileNotFoundError:
        print(f"File {file_path} not found!")
        return []
    except Exception as e:
        print(f"Error reading stock data: {e}")
        return []

def write_stock_data(inventory, file_path):
    """Save inventory back to file"""
    try:
        with open(file_path, "w") as file:
            for item in inventory:
                line = ",".join(map(str, item))
                file.write(line + "\n")
    except Exception as e:
        print(f"Error writing stock data: {e}")
