prix=float(input("prix au compteur : "))
heur=int(input("Heure (0 à 23) : "))
if prix<0 or heur<0 or heur>23:
    print(f"Erreur")
if heur>=20 and heur<6:
    print("À payer :",prix*1.5,"DH")
else:
    print("À payer :10.00DH")

