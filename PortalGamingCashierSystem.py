from datetime import datetime

PACKAGES = {
    "1": {"name": "1 Hour", "duration": 1, "price": 80000},
    "2": {"name": "2 Hours", "duration": 2, "price": 160000},
    "3": {"name": "3 Hours", "duration": 3, "price": 240000},
    "4": {"name": "4 Hours", "duration": 4, "price": 320000},
    "5": {"name": "5 Hours (Value Pack)", "duration": 5, "price": 350000},
    "6": {"name": "10 Hours", "duration": 10, "price": 650000}
}

SNACKSBEVERAGES = {
    "7": {"name": "Redbull", "price": 50000},
    "8": {"name": "Coke Zero", "price": 25000},
    "9": {"name": "Coke OG", "price": 25000},
    "10": {"name": "Still Water", "price": 50000},
    "11": {"name": "Sparkling Water", "price": 50000},
    "12": {"name": "Sprite", "price": 25000},
    "13": {"name": "Monster", "price": 55000},
    "14": {"name": "Strawberry Protein Bar", "price": 45000},
    "15": {"name": "Nutella Bar", "price": 25000},
    "16": {"name": "Cadbury", "price": 25000}
}

def record_transaction():
    print("=" * 70)
    print("            PORTAL GAMING CENTER AUTOMATED CASHIER SYSTEM          ")
    print("=" * 70)
    print("--- GAMING PACKAGES ---")
    for key, val in PACKAGES.items():
        print(f"[{key}] {val['name']} -> Rp {val['price']:,}")
    
    print("\n--- SNACKS & BEVERAGES ---")
    for key, val in SNACKSBEVERAGES.items():
        print(f"[{key}] {val['name']} -> Rp {val['price']:,}")
        
    print("-" * 70)
    print("Type 'done' when you clock out and change shift. ")
    print("DON'T FORGET TO Z-REPORT ON SENET AND SEND THEM TO GROUP AFTERWARDS!!")
    print("=" * 70)

    totalrevenue = 0
    todaytransactions = []

    while True:
        choice = input("\nSelect item number (1-16) or 'done': ").strip().lower()
        if choice == 'done':
            break
            
        if choice in PACKAGES:
            item = PACKAGES[choice]
        elif choice in SNACKSBEVERAGES:
            item = SNACKSBEVERAGES[choice]
        else:
            print("ENTER A NUMBER FROM 1 TO 16 OR PRESS 'done' IF YOU'RE FINISHED.")
            continue

        try:
            count_str = input(f"How many units of {item['name']}? ").strip()
            quantity = int(count_str)
            if quantity <= 0:
                print("[!] Quantity must be greater than 0.")
                continue
        except ValueError:
            print("[!] Please enter a valid number.")
            continue
            
        subtotal = item["price"] * quantity
        totalrevenue += subtotal

        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        transaction_detail = f"[{current_time}] {quantity}x {item['name']} = Rp {subtotal:,}"
        todaytransactions.append(transaction_detail)
        
        print(f"[OK] Recorded: {quantity}x {item['name']} -> Rp {subtotal:,}")

    if todaytransactions:
        file_name = f"cashier_report_{datetime.now().strftime('%Y-%m-%d')}.txt"
        with open(file_name, "a", encoding="utf-8") as f:
            f.write("\n".join(todaytransactions) + "\n")
            f.write(f"TOTAL REVENUE TODAY: Rp {totalrevenue:,}\n")
            f.write("-" * 50 + "\n")

        print("\n" + "=" * 50)
        print("                     Z REPORT                      ")
        print("=" * 50)
        for t in todaytransactions:
            print(t)
        print("-" * 50)
        print(f"TOTAL OVERALL REVENUE: Rp {totalrevenue:,}")
        print("=" * 50)
    else:
        print("\nNo transactions today.")

if __name__ == "__main__":
    record_transaction()