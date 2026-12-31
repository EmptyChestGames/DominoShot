def inputValidation(choices):
    while True:
        try:
            choice = int(input("Select an Option: "))
            if choice in choices:
                return choice
        except ValueError:
           print("Invalid Value")