licenses = 4
unitPrice = 18500
handlingFee = 1200
vatMultiplier = 1.075

subtotal = (licenses * unitPrice) + handlingFee
finalPayable = subtotal * vatMultiplier

print(f"Subtotal: ₦{subtotal}")
print(f"Final gross payable amount: ₦{finalPayable}")