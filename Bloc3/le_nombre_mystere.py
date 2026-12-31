es = 0
while True:
    n = int(input("nombre : "))
    es = es + 1
    if n > 37:
        print("Trop grand")
    elif n < 37:
        print("Trop petit")
    else:
        print(f"Bravo, trouvé en {es} essais")     
        break