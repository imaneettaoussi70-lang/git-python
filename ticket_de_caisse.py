#Le programme demande : l’article, son prix, la quantité, puis la remise en %. Il affiche : le total, la remise en dirhams et le prix à payer.
article=input("Article : ")
prix=float(input("Prix : "))
quantite=int(input("Quantité :" ))
roumis_pourcent=float(input("Remise en % : "))
total=prix*quantite
remise=total*roumis_pourcent/100
a_payer=total-remise
print(quantite,"x", article)
print("total :",format(total, ".2f"), "DH")
print("remise :",format(remise, ".2f"), "DH")
print("a_payer :",format(a_payer, ".2f"), "DH")


