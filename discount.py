def calculate_discount(price, discount_percent):
    return price - (price * discount_percent / 100) if discount_percent >= 20 else price

price = float(input("Enter original price: "))
discount_percent = float(input("Enter discount percentage: "))

final_price = calculate_discount(price, discount_percent)
print(f"Final price: {final_price:.2f}")
