# Store seasons in a tuple
seasons = ("Winter", "Spring", "Summer", "Autumn")

# Store months for each season in sets
winter = {12, 1, 2}
spring = {3, 4, 5}
summer = {6, 7, 8}
autumn = {9, 10, 11}

# Ask the user for the month number
month = int(input("Enter the month number (1-12): "))

if 1 <= month <= 12:
    if month in winter:
        season = seasons[0]
    elif month in spring:
        season = seasons[1]
    elif month in summer:
        season = seasons[2]
    else:
        season = seasons[3]

    print(f"Month {month} is in {season}.")
else:
    print("Invalid month! Please enter a number from 1 to 12.")
