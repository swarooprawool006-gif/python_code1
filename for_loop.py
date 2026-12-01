for x in range(5):
    print(x)

for x in range(10,20):# prints numbers from 10 to 19
    print(x)

for x in range(10,20,2):# prints even numbers from 10 to 18
    print(x)

sum = 0
for x in range(10,21):# adds numbers from 10 to 20
    sum = sum + x
    print(sum)
print("The sum of numbers from 10 to 20 is:", sum)

for x in range(10,21):
    if x % 2 == 0:
        print(x, "is even")

for x in range(10,21):
    if x % 2 != 0:
        print(x, "is odd")        
