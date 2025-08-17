def calculate_discount(price, discount_percent):
  # Apply discount only if it's 20% or higher
  if discount_percent >= 20:
    discount_amount = price * (discount_percent / 100)
    final_price = price - discount_amount
    return final_price
  else:
    # No discount applied
    return price

# Prompt user for input
price = float(input("Enter the original price of the item:"))
discount_percent = float(input("Enter the discount percentage: "))


# Call the function
final_price = calculate_discount(price, discount_percent)

# Print result
if discount_percent >= 20:
    print(f"Final price after {discount_percent}% discount: {final_price:.2f}")
else:
    print(f"No discount applied. Original price: {final_price:.2f}")