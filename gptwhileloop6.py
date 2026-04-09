total = 0
count = 0

while True:
    user_input = input("Enter a number (or 'stop'):")
    if user_input.lower() == "stop":
        break
    number = int(user_input)
    total += number
    count += 1

average = total/count
print ("Total sum:", total)
print ("Numbers entered:", count)
print ("Average", average)
