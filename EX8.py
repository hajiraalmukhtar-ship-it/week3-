import calendar

# Get year and month from user
year = int(input("Enter year (e.g., 2025): "))
month = int(input("Enter month (1-12): "))

# Print calendar for the specified month and year
print(calendar.month(year, month))