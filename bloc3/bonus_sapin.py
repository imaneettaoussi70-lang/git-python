#Le programme demande : une hauteur. Il affiche : un sapin centré, avec une ligne par étage.
h=int(input("Entrer hauteur :"))
for i in range(1,h+1):
 print(" " * (h-i) + "*" * (2*i-1))