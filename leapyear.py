def leapyear(year):
    if year % 4 == 0 :
        return "Leap Year"
    else:
        return "Not a Leap Year"
2008
year = int(input("Enter a year: "))
print(year)
print(leapyear(year))
