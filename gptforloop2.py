count = 0
sum = 0

for number in range (1, 31):
    if number % 6 == 0:
        print (number)
        count += 1
        sum += number
print (f"we have {count} such numbers")
print ("total sum:", sum)