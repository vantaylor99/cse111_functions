"""
Author: Van Taylor
Purpose: Create an order receipt from information stored inside of a CSV.
"""

# My added creativity isn't much but I tried to do something. I formatted the date and time in a different way and then also added a "catch all" type of except statement towards the end. 



import csv
import time

def main():
  PRODUCT_INDEX = 0
  NAME_INDEX = 1
  PRICE_INDEX =2
  QUANTITY_INDEX = 1
  subtotal = 0
  tax = 0.06

  from datetime import datetime
  now = datetime.now()

  product_dictionary = read_dictionary("products.csv", PRODUCT_INDEX)
  print(product_dictionary)

  try:
    with open ("request.csv", "rt") as csv_file:
      reader = csv.reader(csv_file)

      next(reader)
      print("Freddy Myers")
      print("Request Items: ")
      for row in reader:
        if len(row) != 0:
          product = row[PRODUCT_INDEX]
          quantity = row[QUANTITY_INDEX]
          quantity = int(quantity)
          if product in product_dictionary:
            product_info = product_dictionary[product]
            name = product_info[NAME_INDEX]
            price = float(product_info[PRICE_INDEX])
            cost = quantity * price
            subtotal += cost
            print(f"{name}: {quantity} @ {price} Total Cost:${cost:.2f}")
      calculated_tax = subtotal * tax
      total = subtotal + calculated_tax
      print(f"${subtotal:.2f}")
      print(f"Tax: ${calculated_tax:.2f}")
      print(f"Total: ${total:.2f}")
      print("Thank you")
      print(now.strftime("%A, %B %d, %Y %I:%M %p"))

  
  except FileNotFoundError as FileError:
    print(f"{FileError} Error, file not found.")
  except PermissionError as PermError:
    print(f"{PermError} Error, insufficient permissions")
  except KeyError as Error2:
    print(f"{Error2} Error, Key in dictionary error.")
  except Exception as e:
    print(f"Unexpected error: {e}")













  


def read_dictionary(filename, key_column_index):
  """Read the contents of a CSV file into a compound
  dictionary and return the dictionary.
  Parameters
      filename: the name of the CSV file to read.
      key_column_index: the index of the column
          to use as the keys in the dictionary.
  Return: a compound dictionary that contains
      the contents of the CSV file.
  """
  
  # Create an empty dictionary
  dictionary = {}

  with open (filename, "rt") as csv_file:
    reader = csv.reader(csv_file)

    next(reader)

    for row in reader:
      if len(row) != 0:
        key = row[key_column_index]
        dictionary[key] = row


  return dictionary




if __name__ == "__main__":
    main()