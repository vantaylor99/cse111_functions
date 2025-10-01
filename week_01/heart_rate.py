"""
Author: Van Taylor
Purpose: Review coding in python / calculate heart rate
"""

"""
When you physically exercise to strengthen your heart, you
should maintain your heart rate within a range for at least 20
minutes. To find that range, subtract your age from 220. This
difference is your maximum heart rate per minute. Your heart
simply will not beat faster than this maximum (220 - age).
When exercising to strengthen your heart, you should keep your
heart rate between 65% and 85% of your heart's maximum rate.
"""

age = int(input("\n\nWhat is your age? "))

max = 220 - age 

range_low = max * 0.65 
range_high = max * 0.85

rounded_low = round(range_low)
rounded_high = round(range_high)

print(f"When you exercise to strengthen your heart, you should keep your heart rate between {rounded_low} and {rounded_high} beats per minute.\n\n")

