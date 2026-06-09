# running a user input calender 

# using python in-built calender 
import calendar

# Asking user input for year
year = int(input("Enter a year: "))

# Asking user input for month
month = input("Enter a month (number or full name): ")

# Checking if the user input is a number or a digit for the months
if month.isdigit():
    month = int(month)
else:
    # Converting months name to months number
    months = {
        "january": 1,
        "february": 2,
        "march": 3,
        "april": 4,
        "may": 5,
        "june": 6,
        "july": 7,
        "august": 8,
        "september": 9,
        "november": 10,
        "december": 12
    }
    
    month = months.get(month.lower())
    
# validating month
if month is None or month < 1 or month > 12:
    print("Invalid month entered.")
else:
    # Print the calender for the sprcified month and year
    print("\n")
    print(calendar.month(year, month))