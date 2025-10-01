"""
Author: Van Taylor
Purpose: Practice using lists and appending things to lists. 
"""
import random

def main():
    numbers_list = [16, 2, 52, 1]
    print(numbers_list)

    append_random_numbers(numbers_list) 
    append_random_numbers(numbers_list, 3) 
    print(numbers_list)

    words_list = []
    append_random_words(words_list, 8)  
    print(words_list)

    zipped_list = zip_lists(words_list, numbers_list)
    print("Zipped List:")
    print(zipped_list)

   
    for word, number in zipped_list:
        if number == 1:
            print(f"{number} {word}.")
        else:
            print(f"{number} {word}s")

def append_random_numbers(numbers_list, quantity=1):
    for i in range(quantity):
        unrounded = random.uniform(0, 100)
        rounded = round(unrounded)
        numbers_list.append(rounded)

def append_random_words(words_list, quantity=1):
    word_choices = ["Apple", "Banana", "Cheerio", "Dog", "Cat"]
    for i in range(quantity):
        word = random.choice(word_choices)
        words_list.append(word)

def zip_lists(words_list, numbers_list):
    return list(zip(words_list, numbers_list))

if __name__ == "__main__":
    main()
