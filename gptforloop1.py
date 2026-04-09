even_count = 0
even_sum = 0

for number in range (1, 21):
    if number % 2 != 0:
        print (number)
    else:
        even_count += 1
        even_sum += number
print ("Even count:", even_count)
print ("Even sum:", even_sum)