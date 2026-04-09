total = 0 

while True:
    user_input = input("Enter a number (or 'stop') to finish:")
    if user_input.lower() == "stop":
        break
    total += int(user_input)
print ("Total sum:", total)

