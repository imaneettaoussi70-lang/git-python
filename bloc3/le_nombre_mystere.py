#Le programme demande : un nombre, encore et encore, jusqu’à ce que ce soit 37. Il affiche : « Trop petit » ou « Trop grand » après chaque essai, puis le nombre d’essais à la fin.
compteur=0
while True:
    nombre=int(input("Entrer un nobre :"))
    compteur+=1
    if nombre==37:
        print("Bravo, trouvé en",compteur+1,"essai")
        break
    if nombre<37:
        print("Trop petit")
    else:
        print("Trop grand")
