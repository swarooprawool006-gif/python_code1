import csv 
with open("Desktop\\python_code\\data.csv", "r") as file:
    data = csv.reader(file, delimiter=' ')
    for row in data:
        print(' '.join(row))
    