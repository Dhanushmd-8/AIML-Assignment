name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")
if age < 13:
    category = "Child"
elif age < 20:
    category = "Teenager"
elif age < 60:
    category = "Adult"
else:
    category = "Senior Citizen"

print("\n--- Personalized Message ---")
print(f"Hello {name}!")
print(f"You are {age} years old, which makes you a {category}.")
print(f"It's awesome that you enjoy {hobby}!")
print("Keep learning and growing! ")