number = 1
total_sum = 0
count = 0

while total_sum < 50:
    total_sum += number
    count += 1
    last_number = number
    number += 1
print ("Total sum:", total_sum)
print ("last number added:", last_number)
print ("Total numbers added:", count) 