Prix = float(input("Prix "))
Heure = int(input("Heure "))
if Heure >= 6 and Heure < 20 and Prix >= 0:
    print(f"{Prix:.2f} DH")
elif Heure <= 6 and Heure >= 1 :
    print(f"{Prix * 1.5:.2f} DH")
elif Heure >= 20 and  Heure <= 23:
        print(f"{Prix * 1.5:.2f} DH")
else :
    print("erreur")

