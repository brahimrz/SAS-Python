First = int(input(" First number : "))
Second = int(input(" Second number: "))
if First > 0 and Second > 0:
    print("positif")
elif First < 0 and Second < 0:
    print("positif")
elif First < 0 or Second < 0:
    print("négatif")
elif First == 0 or Second == 0:
    print("nul")
