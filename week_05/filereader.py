"""
Author: Van Taylor
Purpose: Practice reading CSV files.
"""

import csv

def main():
    full_list, count = read_file("provinces.txt")

    full_list.pop()
    full_list.pop(0)
    print(full_list)
    for i in range(len(full_list)):
        if full_list[i] == "AB":
            full_list[i] = "Alberta"
            
    count = full_list.count("Alberta")
    print(f"Alberta occurs {count} times in the modified list. ")
    



def read_file(filename):
    full_list = []
    count = 0

    

    with open(filename, "rt") as csv_file:
        reader = csv.reader(csv_file)

        for row in reader:
            
            if len(row) != 0:
                province = row[0]
                full_list.append(province)  
    return full_list, count 


if __name__ == "__main__":
    main()
