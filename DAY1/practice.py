name = "Manjeet"
title = "Shaw"
age = 25
# print(name)
# print(type(age))
# print(name.upper())
# print(name + title)
city = "Kolkata"
# print(city[start:end])
# print(city[0:3])
text = "Keyboard"
product = "Laptop"
amount= 55000
quantity = 3
price = 1500
# print(quantity * price)
# print(f"{product} sold in {city} for{amount}")

amount = 18000
# print(amount > 20000)

product = ["Laptop", "Mouse", "Phone", "Keyboard",]
amounts = [55000,1200, 20000, 1500]

# print(product[0])
# print(product[-1])
# print(product[1:3])
# print(len(product))


product.append("Monitor")
product.remove("Mouse")
product[0] = "Gaming Laptop"
print("Phone" in product)


print(sum(amount))
print(max(amount), min(amounts))
print(sorted(amount))
print(sorted(amount,reverse=True))