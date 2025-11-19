# # # ────── Electricity Bill Calculator ──────
print(" Electricity Bill Calculator")
units = int(input("Enter units consumed: "))
bill = 0

if units <= 100:
    bill = units * 25
elif units <= 200:
    bill = 100 * 25 + (units - 100) * 35
else:
    bill = 100 * 25 + 100 * 35 + (units - 200) * 45

print(f"Total Bill: ₦{bill:,}\n")

print("All 10 questions completed successfully! You're a legend!")