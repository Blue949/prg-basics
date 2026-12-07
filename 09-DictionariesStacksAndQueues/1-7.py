Store  = {
'Laptop': 15,
'Desktop PC': 10,
'Monitor': 25,
'Keyboard': 50,
'Mouse': 60,
'External Hard Drive': 30,
'Printer': 12,
'Router': 20,
'USB Flash Drive': 100,
'Graphics Card': 8
}

print("Products Quantity")

for key, value in Store.items():
    print(key, end="   ")
    print(value)

total_amount = 0
for key, value in Store.items():
    total_amount = total_amount + value

print("Total number of products in the store:", total_amount)