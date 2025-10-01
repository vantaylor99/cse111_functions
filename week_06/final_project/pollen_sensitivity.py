"""
Author: Van Taylor
Purpose: Help the user to determine if over the next few days the pollen forecasts will affect them.
"""
import csv
from tkinter import *
from tkcalendar import Calendar
from datetime import datetime
    
# Global variables
grass_sensitivity = 0
tree_sensitivity = 0
weed_sensitivity = 0


# Design variables
background = "#b4b8a5"
background_2 = "#f5e5ba"
font = ("OCR A Extended",12,"bold")
small_font = ("OCR A Extended", 11)

# Calendar Functions
def get_month_year_offset (start_year, start_month, offset):
    # A function to help the calendars show 1 month ahead and to kick over to the next year if using near the end of the year.
    new_month = start_month + offset
    new_year = start_year


    while new_month > 12:
        new_month = new_month -12
        new_year += 1

    return new_year, new_month


def highlight_calendars():
    dictionary = risk_dates(tree_sensitivity, weed_sensitivity, grass_sensitivity)

    for date_string in dictionary:
        date_object = datetime.strptime(date_string, "%Y-%m-%d").date()
        count = dictionary[date_string]

        if count == 0:
            tag = "clear"
        elif count == 1:
            tag = "mild"
        elif count == 2:
            tag = "moderate"
        else:
            tag = "severe"

        calendar_month1.calevent_create(date_object, "", tag)
        calendar_month2.calevent_create(date_object, "", tag)
        calendar_month3.calevent_create(date_object, "", tag)



     
def main():
    global tree_sensitivity, weed_sensitivity, grass_sensitivity
    
    # Main function
    print("Please enter your different sensitivity thresholds. (if you don't have allergies enter 0)")
    sensitivity = get_sens()
    tree_sensitivity = int(sensitivity[0])
    weed_sensitivity = int(sensitivity[1])
    grass_sensitivity = int(sensitivity[2])

    if tree_sensitivity == 0 and weed_sensitivity == 0 and grass_sensitivity == 0:
        print("No sensitivities provided. Skipping calendar highlight.")
        return


    highlight_calendars()


def reset():
    calendar_month1.calevent_remove("all")
    calendar_month2.calevent_remove("all")
    calendar_month3.calevent_remove("all")
    tree_entry.delete(0, END)
    weed_entry.delete(0, END)
    grass_entry.delete(0, END)



def get_sens():
    try:
        tree = int(tree_entry.get())
    except ValueError:
        tree = 0

    try:
        weed = int(weed_entry.get())
    except ValueError:
        weed = 0

    try:
        grass = int(grass_entry.get())
    except ValueError:
        grass = 0

    sensitivity_list = []
    sensitivity_list.append(tree)
    sensitivity_list.append(weed)
    sensitivity_list.append(grass)
    return sensitivity_list


def get_csv(filename):
    # Read the CSV file line by line
    with open(filename, mode="r", newline="") as file:
            count_dict = {}
            reader = csv.DictReader(file)
            for row in reader:
                key = row["date"]
                tree = row["tree"]
                grass = row["grass"]
                weed = row["weed"]
                count_dict[key] = {"tree": int(tree), "weed": int(weed), "grass": int(grass)}
    return count_dict   

def check_tree_sensitivity(sensitivity):
     # Compares users tree sensitivity to pollen forecasts
        #input variable: sensitivity = users sensitivity levels
    # return: dates of when user needs to avoid going outside based on pollen levels.

    dictionary = get_csv("pollen_forecasts.csv")
    caution_days = []
    for day in dictionary:
        value = dictionary[day]
        threshold = value["tree"]


        if threshold > sensitivity :
            cautious_day = day
            caution_days.append(cautious_day)
    
    results = caution_days
    
    return results

def check_grass_sensitivity(sensitivity):
     # Compares users grass sensitivity to pollen forecasts
        #input variable: sensitivity = users sensitivity levels
    # return: dates of when user needs to avoid going outside based on pollen levels.

    dictionary = get_csv("pollen_forecasts.csv")
    caution_days = []
    for day in dictionary:
        value = dictionary[day]
        threshold = value["grass"]


        if threshold > sensitivity:
            cautious_day = day
            caution_days.append(cautious_day)
    
    results = caution_days
    
    return results


def check_weed_sensitivity(sensitivity):
     # Compares users weed sensitivity to pollen forecasts
        #input variable: sensitivity = users sensitivity levels
    # return: dates of when user needs to avoid going outside based on pollen levels.
    dictionary = get_csv("pollen_forecasts.csv")
    caution_days = []
    for day in dictionary:
        value = dictionary[day]
        threshold = value["weed"]


        if threshold > sensitivity:
            cautious_day = day
            caution_days.append(cautious_day)
    
    results = caution_days
    
    return results


def clean_results(list):
     # take the lists of caution_days and loop through them one by one
     index = 0
     for result in list:
          result = list[index]
          print(f"{index + 1}. {result}")
          index = index + 1

def risk_dates(tree_sens, weed_sens, grass_sens):

    pollen_data = get_csv("pollen_forecasts.csv")
    risk_dict = {}

    for date in pollen_data:
        risk_dict[date] = 0

    tree_list = check_tree_sensitivity(tree_sens)
    weed_list = check_weed_sensitivity(weed_sens)
    grass_list = check_grass_sensitivity(grass_sens)

    
    for date in tree_list:
        risk_dict[date] += 1

    for date in weed_list:
        risk_dict[date] += 1

    for date in grass_list:
        risk_dict[date] += 1
    
    return risk_dict


def selected_day_sensitivity(event): 
    selected_date = event.widget.selection_get()

    if tree_sensitivity == 0 and weed_sensitivity == 0 and grass_sensitivity == 0:
        misery_dictionary = {}
    else:
        misery_dictionary = risk_dates(tree_sensitivity, weed_sensitivity, grass_sensitivity)

    dictionary = get_csv("pollen_forecasts.csv")
    date_key = selected_date.strftime("%Y-%m-%d")
    if date_key in dictionary:
        clean_date = selected_date.strftime("%m-%d-%Y")
        selected_day_data = dictionary[date_key]
        tree = selected_day_data["tree"]
        weed = selected_day_data["weed"]
        grass = selected_day_data["grass"]
        misery_level = "Clear"
        misery_text = ""
        if date_key in misery_dictionary:
            misery_level = misery_dictionary[date_key]
            if misery_level == 0:
                misery_text = "Clear"
            if misery_level == 1:
                misery_text = "Mild"
            if misery_level == 2:
                misery_text = "Moderate"
            if misery_level == 3:
                misery_text = "Severe"                
        selected_day_label.config(text=f"\nDate: {clean_date} \nTree: {tree} \nWeed: {weed} \nGrass: {grass} \nMisery Level: {misery_text}")

    else:
        selected_day_label.config(text="\nDate: \nTree: \nWeed: \nGrass:  \nMisery Level: ")



# GUI Code
window = Tk()
window.minsize(900, 750)
window.title("Pollen Sensitivity Calculator")


# Title / icon / welcome message
icon = PhotoImage(file="icon.png")
window.iconphoto(True, icon)
window.config(background=("#b4b8a5"))
title = Label(window,
              text="Welcome to the Pollen Sensitivity Calculator",
              font=(font),
              fg="#421f00",
              bg=(background_2),
              relief=RAISED,
              bd=10,
              padx=2,
              pady=6,)
title.pack(pady=10)


# User entry frames and buttons

input_and_results_frame = Frame(window,bg=background)
input_and_results_frame.pack(pady=10)

entry_frame = Frame(input_and_results_frame,bg=background)
entry_frame.pack(side=LEFT, pady=20)
button_frame = Frame(window, bg=background)
button_frame.pack(anchor="center")

results_frame = Frame(input_and_results_frame, bg=background)
results_frame.pack(pady=10, side=RIGHT, anchor='n')



# Display results for Selected Day


selected_day_label = Label(results_frame,
                           text=("\nDate: \nTree: \nWeed: \nGrass: \nMisery Level:"), 
                           background=(background),
                           font=(font),
                           width=30,
                           justify=LEFT,
                           anchor="w")
selected_day_label.grid(row=0, rowspan=3, column=2, columnspan=7, padx=5)

tree_label = Label(entry_frame, 
                   text= "Tree Senstivity",
                   font=(small_font),
                   bg=(background))
tree_label.grid(row=0, column=0, pady=10)

tree_entry = Entry(entry_frame)
tree_entry.config(font=(small_font))
tree_entry.config(bg=("white"))
tree_entry.grid(row=0, column=1)


weed_label = Label(entry_frame, 
                   text= "Weed Senstivity",
                   font=(small_font),
                   bg=(background))
weed_label.grid(row=1, column=0, pady=10)

weed_entry = Entry(entry_frame)
weed_entry.config(font=(small_font))
weed_entry.config(bg=("white"))
weed_entry.grid(row=1, column=1)

grass_label = Label(entry_frame, 
                   text= "Grass Senstivity",
                   font=(small_font),
                   bg=(background))
grass_label.grid(row=2, column=0, pady=10)

grass_entry = Entry(entry_frame)
grass_entry.config(font=(small_font))
grass_entry.config(bg=("white"))
grass_entry.grid(row=2, column=1)




# Calendars


calendar_title = Label(window, 
                       text="3 Month Forecast",
                       font=("OCR A Extended",18,"bold"),
                       background=background)
calendar_title.pack(pady=10)


calendar_frame = Frame(window,bg=background)
calendar_frame.pack(pady=5)

today = datetime.today()
today_year = today.year
today_month = today.month

year1, month1, = get_month_year_offset(today_year, today_month, 0)
year2, month2, = get_month_year_offset(today_year, today_month, 1)
year3, month3, = get_month_year_offset(today_year, today_month, 2)


calendar_month1 = Calendar(calendar_frame, selectmode="day", date_pattern="yyyy-mm-dd", year = year1, month =  month1)
calendar_month1.grid(row=0, column=0, padx=5)

calendar_month2 = Calendar(calendar_frame, selectmode="day", date_pattern="yyyy-mm-dd", year = year2, month =  month2)
calendar_month2.grid(row=0, column=1, padx=5)

calendar_month3 = Calendar(calendar_frame, selectmode="day", date_pattern="yyyy-mm-dd", year = year3, month =  month3)
calendar_month3.grid(row=0, column=2, padx=5)

calendar_month1.tag_config("clear", background="#00bf63", foreground="black")
calendar_month1.tag_config("mild", background="#ffde59", foreground="black")
calendar_month1.tag_config("moderate", background="#ff914d", foreground="black")
calendar_month1.tag_config("severe", background="#ff5757", foreground="black")


    

calendar_month1.bind("<<CalendarSelected>>", selected_day_sensitivity)
calendar_month2.bind("<<CalendarSelected>>", selected_day_sensitivity)
calendar_month3.bind("<<CalendarSelected>>", selected_day_sensitivity)



calendar_month2.tag_config("clear", background="#00bf63", foreground="black")
calendar_month2.tag_config("mild", background="#ffde59", foreground="black")
calendar_month2.tag_config("moderate", background="#ff914d", foreground="black")
calendar_month2.tag_config("severe", background="#ff5757", foreground="black")


calendar_month3.tag_config("clear", background="#00bf63", foreground="black")
calendar_month3.tag_config("mild", background="#ffde59", foreground="black")
calendar_month3.tag_config("moderate", background="#ff914d", foreground="black")
calendar_month3.tag_config("severe", background="#ff5757", foreground="black")


# Key
key_frame = Frame(window,bg=background)
key_frame.pack(pady=20)
key_image = PhotoImage(file="key_with_colors.png")

key_image_label = Label(key_frame,
                  image=key_image,
                  background=(background))
key_image_label.pack(pady=0)

calculate_button = PhotoImage(file="calculate_button.png")
button = Button(button_frame, image=calculate_button)
button.config(command=main)
button.config(font=(font))
button.config(bg=(background))
button.config(activebackground=(background))
button.config(border=0)
button.grid(row=5, column=0, columnspan= 2, pady=6)


reset_frame = Frame(window,bg=background)
reset_frame.pack(pady=5)

reset_button = PhotoImage(file="reset_button.png")
button = Button(reset_frame, image=reset_button)
button.config(command=reset)
button.config(font=(font))
button.config(bg=(background))
button.config(activebackground=(background))
button.config(border=0)
button.grid(row=5, column=0, columnspan= 2, pady=0)
    


def run_on_enter(event):
    main()
window.bind("<Return>", run_on_enter)

window.mainloop()