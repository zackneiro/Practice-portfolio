''' 
1. Get the users input and save it to variable.
    If input is empty:
        Print error message
        Go back to step 1.
2. Convert the value to int.
3. If value is not available to convert to int.
        Print error message.
        Go back to step 1.
4. If value is less or equal 0:
        Print error message
        Go back to step 1.
5. If value is more than 122:
        Print error message
        go back to step 1.
6. If value is <= 2:
        Print "Toddler."
7. If value <= 12:
        Print "Childhood"
8. If value <= 19:
        Print "Teenager"
9. If value <= 29:
        Print "Young Adults"
10. If value <= 64
        Print "Adult"
    Else:
        Print "Senior"
11. Stop the loop
'''

EMPTY_INPUT_ERROR = "Error: age cannot be empty."
INVALID_NUMBER_ERROR = "Error: age must be a whole number."
OUT_OF_RANGE_ERROR = "Error: age must be between 1 and 122."

while True:
    age_text = input("Please, enter your age: ")
    if not age_text:
        print(EMPTY_INPUT_ERROR)
        continue
    try:
        age = int(age_text)
    except ValueError:
        print(INVALID_NUMBER_ERROR)
        continue
    if age <= 0 or age > 122:
        print(OUT_OF_RANGE_ERROR)
        continue

    if age <= 2:
        print("Toddler")
    elif age <= 12:
        print("Child")
    elif age <= 19:
        print("Teenager")
    elif age <= 29:
        print("Young adult")
    elif age <= 64:
        print("Adult")
    else:
        print("Senior")

    break     
        
