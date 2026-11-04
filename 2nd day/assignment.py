customer_name = input("Enter your name: ")
item_count = int(input("Item count: "))
unit_price = float(input("Unit price: "))

total = item_count * unit_price
total_with_vat = round(total * 1.13, 2)  # Adding 13% VAT and rounding to 2 decimal places

print("\n--- Receipt ---")
print(f"Customer name: {customer_name}")
print(f"Item Count: {item_count}")
print(f"Unit price: NPR {unit_price:.2f}")
print(f"Total: NPR {total:.2f}")
print(f"Total with VAT (13%): NPR {total_with_vat:.2f}")