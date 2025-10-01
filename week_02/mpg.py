"""
Author: Van Taylor
Purpose: Practice writing functions and calculate gas mileage for vehicles.
"""

def main():
    # Get odometer values in U.S. miles from the user.
    odometer_first = float(input("Enter the first odometer reading (miles): "))
    odometer_second = float(input("Enter the second odometer reading (miels): "))

    # Get fuel value in U.S. gallons from user.  
    fuel = float(input("Enter the amount of fuel used (gallons): "))


    # Call the miles_per_gallon function and store
    # the result in a variable named mpg.
    mpg = float(miles_per_gallon(odometer_first, odometer_second, fuel))


    # Call the lp100k_from_mpg function to convert the
    # miles per gallon to liters per 100 kilometers and
    # store the result in a variable named lp100k.
    lp100k = lp100k_from_mpg(mpg)


    # Print results. 
    print (f"The gas mileage is {mpg:.1F} miles per gallon. ")
    print (f"The gas mileage is {lp100k:.2F} liters per 100 kilometers. ")




def miles_per_gallon(start_miles, end_miles, amount_gallons):
  """Compute and return the average number of miles
  that a vehicle traveled per gallon of fuel.
  Parameters
  start_miles: An odometer value in miles.
  end_miles: Another odometer value in miles.
  amount_gallons: A fuel amount in U.S. gallons.
  Return: Fuel efficiency in miles per gallon.
  """

  result = float((end_miles - start_miles) / amount_gallons)
  return result



def lp100k_from_mpg(mpg):
  """Convert miles per gallon to liters per 100
  kilometers and return the converted value.
  Parameter mpg: A value in miles per gallon
  Return: The converted value in liters per 100km.
  """

  result = 235.215 / (mpg)
  return result


main()