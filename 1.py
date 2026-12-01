price = float(input("Enter the price:"))
quantity = int(input("Enter the Quantity:"))
discount = int(input("Enter the Discount:"))
total = price*quantity
d= total-(total*discount/100)
print("Total Amount: ",d)
