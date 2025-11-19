# # ────── Bus Fare System ──────
print(" Bus Fare System")
full_price = 500  # assuming base fare

age = int(input("Enter passenger age: "))
is_student = input("Are you a student? (yes/no): ").lower()

if age < 10:
    fare = 0
    print("Free ride!")
elif is_student == "yes":
    fare = full_price / 2
    print("Student discount applied")
elif age <= 17:
    fare = full_price / 2
    print("Youth fare")
else:
    fare = full_price

print(f"Fare: ₦{fare}\n")