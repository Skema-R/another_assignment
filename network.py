# 6️⃣ Phone Network Checker



mtn = "070" and "080"
airtel = "081"
glo = "090"

num =input("Type in your number: ")


if num.startswith("070") or num.startswith("080"):
    print("This is MTN number")
elif num.startswith("081"):
    print("This is AIRTEL")
elif num.startswith("090"):
    print("This is GLO")
else:
    print("Unknown Network")