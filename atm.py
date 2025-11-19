# 4️⃣ ATM Withdrawal Simulation



balance = 5000
withdraw = input("how much do you want to withdraw?: ")
amount = int(withdraw)

if amount<=0:
    print('Invalid amount')
elif amount > balance:
    print('insfficient balance')
else:
   currentBalance = balance-amount
   print(f"You current balance is: {currentBalance}")
