#   Les tuples sont des structures de données immuables qui peuvent contenir plusieurs éléments
w = (1,12,7)
print(w)

#   La longueur
print(len(w))

#   Accès aux éléments par index (attention, le premier élément est à l'index 0)
print(f"{'Premier élément :':<20} {w[0]}")
print(f"{'Deuxième élément :':<19} {w[1]}")
print(f"{'Troisième élément :':<20} {w[2]}")

#   Affectation d'un élément du tuple
x = w[0]
print(f"{'x :':<4} {x}")

#   Affectation des éléments du tuple de manière multiple
x, y, z = w
print(f"{'x :':<4} {x}")
print(f"{'y :':<3} {y}")
print(f"{'z :':<4} {z}")

#   Affectation à tous les éléments du tuple est une réaffectation (ce n'est plus le même tuple)
w = (1,2,3)
print(w)
w = (w[0], w[0], w[0])
print(w)
w = (1,2)
print(w)

#   Affectation à un élément du tuple (impossible directement, il faut créer un nouveau tuple)
w[0] = 1