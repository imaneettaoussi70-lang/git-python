#Le programme demande : une durée en secondes. Il affiche : la même durée en heures, minutes et secondes.
Durée_en_secondes=int(input("Entrez une duree en second"))
Heurs=Durée_en_secondes//3600
minutes=(Durée_en_secondes % 3600)//60
secondes=Durée_en_secondes % 60
print(f"{Heurs:02d}:{minutes:02d}:{secondes:02d}")


