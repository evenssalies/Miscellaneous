#   Identificateurs :   y et f
#   Objets :            5 et lambda

#   y est une variable à valeur numérique : fait référence à l'objet 5 placé en mémoire
const = 1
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