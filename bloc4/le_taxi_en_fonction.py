#Écris prix_course(compteur, heure). Elle reçoit le prix au compteur et l’heure. Elle renvoie le prix à payer : 50 % de plus à partir de 20 h et avant 6 h.
def prix_course(compteur, heure):
    if compteur>=20 or heure<6:
        return compteur*1.5
    else:
        return compteur
assert prix_course(10, 19)==10
assert prix_course(10, 20)==15.0
assert prix_course(10, 5)==15.0
print("tous les tests réussis!")
