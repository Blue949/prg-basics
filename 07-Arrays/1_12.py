categories = ["Food", "Transport", "Rent","Entertainment"]
expenses = [500, 150, 1000, 200]

most_expensive = 0
i = 0
most_expensive_number = 0
for expense in expenses:
    if most_expensive < expense:
        most_expensive = expense
        most_expensive_number = i
    i += 1

print("The most expensive expense category was:", categories[most_expensive_number])