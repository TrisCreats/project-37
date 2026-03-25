while True:
    try:
        age = int(input("Enter your age: "))
        
        if age < 0:
            print("Invalid age! Age cannot be negative.\n")
            continue
        print("Age entered is valid.")

        if age % 2 == 0:
            print("The age is Even.")
        else:
            print("The age is odd.")

        break
    except ValueError:
        print("Error: Please enter a valid number.\n")