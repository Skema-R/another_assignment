# 7️⃣ Two-Number Comparison
# Ask for two numbers.
# Print:
# – Which is larger
# – If they are equal
# – If their sum is even or odd

number1 = input("Input your first number: ")
number_2 = input("Input your second number: ")

num1 = int(number1)
num2 = int(number_2)

if num1  > num2:
    print(f"The largest number is: {num1}")
else:
    num2 > num1
    print(f"The largest number is: {num2}")

if num1 == num2:
    print("they are equal")
else:
    num1 != num2
    print(f"First number {num1} and the Second number {num2} are not equal")
    

if num1 % 2 ==0:
    print(f"First number {num1} is even")
else: 
    num1 % 2 != 0
    print(f"First number {num1} is odd")

if num2 % 2 ==0:
        print(f"Second number{num2} is even")
else: 
    num2 %2 !=0
    print(f" Second number {num2} is odd")