from datetime import date

def calculate_days(dob):
    today = date.today()
    days = today - dob
    return days.days


year = int(input("Enter birth year: "))
month = int(input("Enter birth month: "))
day = int(input("Enter birth day: "))

dob = date(year, month, day)
result = calculate_days(dob)

print("You have lived", result, "days")