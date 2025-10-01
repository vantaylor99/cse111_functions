"""
Author: Van Taylor
Purpose: practice writing object oriented programs.
"""

def main():
  # Create and print a list named fruit.
  fruit_list = ["pear", "banana", "apple", "mango"]
  print(f"original: {fruit_list}")
  print(f"reversed: {fruit_list_reversed()}")
  print(f"append orange: {append_orange()}")
  print(f"insert cherry: {insert_cherry()}")
  print(f"remove banana: {remove_banana()}")
  print(f"pop orange: {pop_orange()}")
  print(f"sorted: {sorted()}")
  print(f"cleared: {clear()}")


def fruit_list_reversed():
  # creates a copy of the dictionary then reverses it.
  return ["mango", "apple", "banana", "pear"]


def append_orange():
   # append orange
   fruit_list = fruit_list_reversed()
   fruit_list.append("orange")
   return fruit_list

def insert_cherry():
   # insert cherry
   fruit_list = append_orange()
   fruit_list.insert(1, "cherry")
   return fruit_list

def remove_banana():
   # remove banana
   fruit_list = insert_cherry()
   fruit_list.remove("banana")
   return fruit_list

def pop_orange():
   # remove banana
   fruit_list = remove_banana()
   fruit_list.pop(4)
   return fruit_list

def sorted():
   # sort list
   fruit_list = pop_orange()
   fruit_list.sort()
   return fruit_list

def clear():
   # clear list
   fruit_list = sorted()
   fruit_list.clear()
   return fruit_list


if __name__ == "__main__":
    main()