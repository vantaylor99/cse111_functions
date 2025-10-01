"""
Author: Van Taylor
Purpose: Check understanding of calling built-in PYthon functions and functions that are in standart Python module.
"""

import math


items = int(input("Enter the number of items: "))
items_per_box = int(input("Enter the number of items per box: "))

boxes = items / items_per_box
rounded_boxes = math.ceil(boxes)

print(f"For {items} items, packing {items_per_box} items in each box, you will need {rounded_boxes} boxes.")