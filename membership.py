# # ────── Membership Login ──────
print(" Membership Login")
members = ("Favor", "Blessing", "Joy")
pwd = "abc123"

name = input("Enter your name: ").strip()
entered_pwd = input("Enter password: ")

if name in members:
    if entered_pwd == pwd:
        print("Access granted")
    else:
        print("Password incorrect")
else:
    print("Not registered\n")