def calculate_total(price, quantity, discount):
    total = price * quantity
    discount_amount = total * (discount / 100)
    final_amount = total - discount_amount
    return final_amount

if __name__ == "__main__":
    price = float(input("Enter Product Price: "))
    quantity = int(input("Enter Quantity: "))
    discount = float(input("Enter Discount (%): "))

    print("Final Order Amount:", calculate_total(price, quantity, discount))