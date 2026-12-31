def calculate_total(price, quantity):
    total = price * quantity
    tax = total * 0.18
    final_amount = total + tax
    return final_amount


price = 100
quantity = 5

result = calculate_total(price, quantity)

print("Final Amount:", result)
