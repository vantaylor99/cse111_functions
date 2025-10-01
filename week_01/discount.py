"""
Author: Van Taylor
Purpose: Calculate discounts based on what day of the week it is
"""

from datetime import datetime
current_date_and_time = datetime.now()
day_of_week = current_date_and_time.weekday()
day_of_week = 2


price = 1

print("\n\nPlease enter price and quantity of each item. ")
while price != 0:
    price = float(input("What is the unit price? "))
    if price != 0:
        quantity = int(input("How many are you buying? "))
        subtotal =+ price * quantity
        print(f"Subtotal: ${subtotal:.2f}.\n")



subtotal = subtotal
discount = subtotal * 0.10

if subtotal > 50:
    if day_of_week == 1 or day_of_week == 2:
        discounted_total = subtotal - discount
        tax = discounted_total * 0.06
        total = discounted_total + tax
        print(f"\nSubtotal: ${subtotal:.2f}")
        print(f"Discount: ${discount:.2f}")
        print(f"Tax: ${tax:.2f}")
        print(f"Total: ${total:.2f}")
    else:
        tax = subtotal * 0.06
        total = subtotal + tax
        print(f"\nSubtotal: ${subtotal:.2f}")
        print(f"Tax: ${tax:.2f}")
        print(f"Total: ${total:.2f}")
if subtotal < 50 and (day_of_week == 1 or day_of_week == 2):
        tax = subtotal * 0.06
        total = subtotal + tax
        difference_to_discount = 50 - subtotal
        print(f"\nSubtotal: ${subtotal:.2f}")
        print(f"Tax: ${tax:.2f}")
        print(f"Total: ${total:.2f}")
        print(f"There is a special discount today if you spend over $50, you are only ${difference_to_discount:.2f} away from getting 10% off! ")
if subtotal < 50:
    tax = subtotal * 0.06
    total = subtotal + tax
    print(f"\nSubtotal: ${subtotal:.2f}")
    print(f"Tax: ${tax:.2f}")
    print(f"Total: ${total:.2f}")

