import math
Article = input("Article :")
Prix = float(input("Prix : "))
Quantité = int(input("Quantité : "))
Remise = float(input("Remise : "))
total = Quantité * Prix
Remisefinal = total * Remise/100
payer = total - Remisefinal
print(f"{total:.2f}")
print(f"{Remisefinal:.2f}")
print(f"{payer:.2f}")
