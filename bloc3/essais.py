#Pour l’exemple du total, écris sur papier la valeur de n et de total à chaque tour, avant de lancer le code.
n=1
total=0
while n<=5:
    total=total+n
    n=n+1
print(total)
#De 1 à 10 : saute 4 avec continue et arrête-toi à 8 avec break. Écris ce qui va s’afficher avant de lancer.
for n in range(1,11):
    if n==4:
     continue
    if n==8:
     break
print(n)
#Avec while True, demande un mot encore et encore, jusqu’à ce que l’on tape « stop ». Sors avec break.
while True:
   mot=input("Mot :")
   if mot=="stop":
       break
print(mot)