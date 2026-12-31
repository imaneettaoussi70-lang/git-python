def factorielle(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact
def est_carre_parfait(nombre):
    i=0
    while i*i<=nombre:
        if i*i==nombre:
            return True
        i=i+1
    return False
print(factorielle(0))
print(est_carre_parfait(0))
    
    





