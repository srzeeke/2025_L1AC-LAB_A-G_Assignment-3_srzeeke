# Small program to calculate how many days are left until someone's next birthday

# Import the datetime module 
# use "from" so we dont need to write the prefix everytime
from datetime import datetime as dt

# Write a function days_until_birthday(month,day) that:
def days_until_birthday(month, day):

# Gets today's date using datetime.date.today().
# had to add .date() because the time can mess up the calculation.
    today = dt.today().date()

# Creates a datetime.date object for the birthday in the current year
    try:
        birthday_this_year = dt(today.year, month, day).date()
    except ValueError:
        print(f"Error: {month}/{day} is not a valid date D:")
        return None

# If the birthday has already passed this year, calculate it for the next year.
    if birthday_this_year < today:
        birthday_next_year = dt(today.year + 1, month, day).date()
        days_left = (birthday_next_year - today).days
    else:
        days_left = (birthday_this_year - today).days
    return days_left

# Write a function birthday_message(name, month, day) that uses the above function to print: "Hello Jason! Your birthday is in 84 days."
def birthday_message(name, month, day):
    days_left = days_until_birthday(month, day)

    if days_left is not None:
        if days_left == 0:
            print(f"Hello {name}! It's your birthday today!!! Happy birthday")
        else:
            print(f"Hello {name}! Your birthday is in {days_left} days.")

# User input
print("----Birthday Countdown----")
name = input("Enter your name: ")
month = int(input("Enter your birthmonth (1-12): "))
day = int(input("Enter your birth date (1-31): "))

birthday_message(name, month, day)