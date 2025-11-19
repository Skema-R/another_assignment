
# Salary Calculator

salary = input("How much is yout  Salary?")
tax = 15/100
print(tax)
bonus =  input('How much is the bonus')
net= int(salary) + int(bonus)
rate = tax * net
gross = net - rate
print(f"Your net is {net} \n Rate is {rate} \n Tax is {tax} \n while gross profit is {gross}")