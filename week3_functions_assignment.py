# Function to calculate the discount
def calculate_discount(price, discount_percent):
    # If discount is 20% or higher
    if discount_percent >= 20:
        # Calculate the amount to reduce
        discount_amount = price * (discount_percent / 100)
        # Calculate the final price
        final_price = price - discount_amount
        return final_price
    else:
        # No discount applied, return original price
        return price

# Ask the user for original price
price = float(input("Enter the original price: "))

# Ask the user for discount percentage
discount_percent = float(input("Enter the discount percentage: "))

# Get the final price by calling the function
final_price = calculate_discount(price, discount_percent)

# Check if discount was applied and print the result
if discount_percent >= 20:
    print("Discount applied!")
    print("Final price after discount is:", final_price)
else:
    print("No discount applied.")
    print("Original price is:", price)
