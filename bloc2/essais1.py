#Demande un nombre et dis s’il est pair ou impair, avec %. Essaie 0, 7 et -4.
nombre=int(input("Donne un nombre : "))
if nombre % 2 == 0:
    print(f"nombre pair")
else:
    print(f"nmbre impaire")
#Reprends le premier exemple avec 17, 18 et 19. Prévois la réponse avant de lancer.
age=int(input("Donne ton age : "))
if age >= 18:
    print("Majeur")
else:
    print("Mineur")
#Écris le test note >= 10 avant le test note >= 14. Que donne 16 ?
note = 16
if note >=10:
    print(f"Admis")
elif note >= 14:
    print("Bien")
#Écris la condition « la note est entre 0 et 20 », puis la condition contraire.
if note > 0 and note < 20:
    print(f"la note est entre 0 et 20")
else:
    print(f"la note n est entre 0 et 20")
