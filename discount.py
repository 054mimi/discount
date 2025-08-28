def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.
    Only applies the discount if discount_percent >= 20.
    
    :param price: Original price of the item (float or int)
    :param discount_percent: Discount percentage (float or int)
    :return: Final price after discount if >= 20%, else original price
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        return price - discount_amount
    else:
        return price


# Main program
try:
    # Prompt user for inputs
    price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Calculate final price
    final_price = calculate_discount(price, discount_percent)

    # Output result
    print(f"The final price after applying discount (if any) is: {final_price:.2f}")

except ValueError:
    print("Invalid input. Please enter numeric values for price and discount.")
