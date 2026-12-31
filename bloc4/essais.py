#Dans le deuxième exemple, pourquoi a vaut None ?
#La fonction double_affiche() utilise print() pour afficher le résultat à l'écran, mais elle ne contient pas de return.
#Change un assert pour qu’il soit faux, lance le programme et lis le message en partant de la dernière ligne.
def double(x):
    return x*2
assert double(0)==0
assert double(4)==8
assert double(-1)==-2
print("tout va bien")
#Transforme ton challenge « Mention d’une note » en fonction mention(note) qui renvoie un texte.
def mention(note):
    if note < 10:
        return "Insuffisant"
    elif note < 12:
        return "Passable"
    elif note < 14:
        return "Assez bien"
    elif note < 16:
        return "Bien"
    else:
        return "Très bien"
print(mention(19))