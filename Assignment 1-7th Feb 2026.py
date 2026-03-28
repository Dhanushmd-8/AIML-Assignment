correct_password = "admin123"   # predefined password
attempts = 0
max_attempts = 3

while attempts < max_attempts:
    password = input("Enter your password: ")

    # Check password using if-else
    if password == correct_password:
        print(" Login successful!")
        break
    else:
        attempts += 1
        
        # Nested if for remaining attempts
        if attempts < max_attempts:
            print(" Wrong password! Try again.")
            print("Attempts left:", max_attempts - attempts)
        else:
            print(" Too many wrong attempts! Account locked.")