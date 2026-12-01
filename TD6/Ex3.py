# liste = ['a', 450, 3.14, True, "Hello World!" ]
# #         0    1     2     3         4
# #        -5   -4    -3    -2        -1
# print(liste)
# print(liste[3])
# print(liste[-2])
# #print(liste[-6])
#
# liste[3] = False
# print(liste)
# i = liste.index(450)
# print(i)
# #i = liste.index(200)
# if 200 in liste:
#     print("Dans la liste")
# else:
#     print("Non dans la liste")
#
# if not 200 in liste:
#     print("Pas dans la liste")
#
# print(f'Longueur: {len(liste)}')
# liste = [1, 4, 6, 3, 1, 9, 4, 3, 1]
# print(f'nb de 1: {liste.count(1)}')
# print(f'nb de 4: {liste.count(4)}')
# print(f'nb de 2: {liste.count(2)}')

# liste=[10,20,30]
# print(liste)
# liste.append(40)
# print(liste)
# # liste.append(50, 60]
# liste.insert(2,25)
# print(liste)

liste = [10,20,30,40,50,60]
liste.remove(20)
print(liste)
el_sup = liste.pop(3)
print(el_sup)
print(liste)

liste.clear()
print(liste)