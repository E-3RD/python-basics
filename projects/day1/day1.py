price = int(input("Enter the price per item: "))
quantity = int(input("Enter the quantity: "))

total = price * quantity

print("Total:", total)

if total >= 200000:
    print("Large order")
elif total >= 100000:
    print("Medium order")
else:
    print("Small order")