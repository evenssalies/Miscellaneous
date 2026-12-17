#   Identificateurs :   y et f
#   Objets :            5 et lambda

#   y est une variable à valeur numérique : fait référence à l'objet 5 placé en mémoire
const = 2
print(const)

#   f est une variable à valeur fonctionnelle : fait référence à la fonction lambda placée en mémoire
f = lambda x: x/2-1
print(f(const))

# Types de l'objet, pas de la variable
print(type(const))
print(type(f))
print(type(f(const)))

#   Teste le type
print(type(f(const)) == int)

#   Nouvelles affectations
#       Incrémentation de la variable const de 1
const += 1
#       Redéfinition de f comme fonction de deux arguments
f = lambda x,y: x/2-1+y     
print(f(const,3))

#   La variable est dynamiquement typée : son type peut changer au cours de l'exécution
print(type(const))

#   Fonctions mathématiques
#       Importe l'objet module math pour les fonctions mathématiques
import math
#       On a importé math.sqrt, math.sin, etc.
print(math.sqrt(const))
print(math.sin(const*3.14159/4))
#       En faisant int(), on fait appel au constructeur de type int pour convertir le résultat en entier
print(int(math.sin(const*3.14159/4)))
#       On aurait pu importer directement les fonctions avec "from math import sqrt, sin, etc." et les utiliser sans préfixe "math."
from math import sqrt as racine, sin as sinus
print(racine(const))
print(sinus(const*3.14159/4))

#   Fonction définie avec def est plus rapide que lambda pour des calculs complexes
#       Variable globale
const = 1
#       Variable fonctionnelle
f = lambda x,n: x**2 + (x**2+const)**n
print(f(3, 2))
#   Définition de la fonction avec def, où la variable globale const est utilisée et modifiée, et a est une variable locale
def f(x,n):
    global const
    const += 1
    a = x**2
    return a + (a+const)**n
print(f(3, 2))
#   Donc si const change en dehors de la fonction, le résultat de la fonction change aussi
const -= 1
print(f(3, 2))

#   Fonction commentée
def somme(a,b):
    '''Retourne la somme des entiers d'un intervalle [a, b]'''
    return sum(range(a, b+1))
print(somme(1, 5))
help(somme)