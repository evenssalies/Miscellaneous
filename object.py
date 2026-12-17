#   Définir une matrice 2 x 2
#       La matrice est représentée par une liste de listes imbriquées, où chaque sous-liste représente une ligne et chaque élément de la sous-liste représente une colonne
matrix_X = [[1, 2], [1, 4]]

#   Affiche la matrice
for row in matrix_X:
    print(row)

#   Affiche la position de l'élément 2 de la première ligne de la matrice
#       Utilise la méthode index pour trouver la position de l'élément 2 dans la première ligne de l'objet (une matrice) matrix_X
print(matrix_X[0].index(2))