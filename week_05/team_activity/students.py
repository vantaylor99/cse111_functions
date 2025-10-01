"""
Author: Van Taylor
Purpose: Read and organize the students.csv file.
"""
import csv




def main():
   ID_INDEX = 0
   NAME_INDEX = 1
   student_dictionary = read_dictionary("students.csv", ID_INDEX)
   user_input = input("Please enter an ID: ").strip(" ")
   user_input = user_input.replace("-", "")


   if user_input in student_dictionary:
    try:
        current_name = student_dictionary[user_input]
        print(current_name[1])
        pass
    except KeyError as error:
        if len(user_input) < 9:
            print(f"{error} input not accepted, please enter a 9 digit ID number.")
    except KeyError as error2:
        if len(user_input) > 9:
            print(f"{error2} input not accepted, please enter a 9 digit ID number.")
    except:
        print("No such student.")
   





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
  dictionary = {}

  with open (filename, "rt") as csv_file:
    reader = csv.reader(csv_file)
    next(reader)

    for row in reader:
        if len(row) != 0:    
            key_ID = row[key_column_index]
            dictionary[key_ID] = row

  return dictionary



if __name__ == "__main__":
    main()