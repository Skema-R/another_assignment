# # ────── Shopping Discount Program ──────
print(" Shopping Discount")
price = float(input("Enter unit price: ₦"))
quantity = int(input("Enter quantity: "))

total = price * quantity
discount = 0

if total >= 20000:
    discount = total * 0.10
    final = total - discount
    print(f"Congratulations! You get 10% discount")
else:
    final = total
    print("No discount applied")

print(f"Subtotal: ₦{total:,.2f}")
print(f"Discount: ₦{discount:,.2f}")
print(f"Final Amount: ₦{final:,.2f}\n")
