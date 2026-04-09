odd_count = 0
odd_sum = 0

for number in range (1, 16):
    if number % 2 != 0:
        print (number)
        odd_count += 1
        odd_sum += number

print (f"we have {odd_count} such numbers")
print ("total sum of numbers is", odd_sum)