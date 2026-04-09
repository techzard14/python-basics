count = 0
sum = 0 

for number in range (1, 51):
    if number % 4 == 0:
     print (number)
    if number % 5 == 0:
        count += 1
    if number % 3 == 0:
        sum += number

print ("numbers divisible by 5 are:", count)
print ("sum of numbers divisible by 3:", sum)