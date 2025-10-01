"""
Author: Van Taylor
Purpose: Calculate the volume of a tire 
"""

# Import / define pi 
import math
pi = math.pi

# User inputs
width = int(input("Enter the width of the tire in mm (ex 205): "))
aspect_ratio = int(input("Enter the aspect ratio of the tire (ex 60): "))
diameter = int(input("Enter the diameter of the wheel in inches (ex 15): "))

# Formula
volume =  (((((pi) * (width**2)) * aspect_ratio ) * (width * aspect_ratio + (2540 * diameter))) / 10000000000)

# Results
print(f"The approximate volume is {volume:.2f} liters. ")



# Import date
from datetime import datetime
current_date_and_time = datetime.now()

# Additional creativity
purchase_yn = input("Would you like to buy tires with the dimensions that you've entered? ")
purchase_yn = purchase_yn.lower()

if purchase_yn == "yes":
    phone = input("What is your phone number? ")
    with open("volume.txt", "a") as volume_file:
        volume_file.write(f"\nTire purchase order: \nCustomer Phone: {phone} Date: {current_date_and_time:%Y-%m-%d} \nTires to be purchased: {width}, {aspect_ratio}, {diameter}, {volume:.2f}\n")
elif purchase_yn == "no":
    with open("volume.txt", "a") as volume_file:
        volume_file.write(f"\nGeneral tire inquiry: {current_date_and_time:%Y-%m-%d}, {width}, {aspect_ratio}, {diameter}, {volume:.2f}\n")

