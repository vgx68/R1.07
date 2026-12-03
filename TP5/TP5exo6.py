T = input("Entre une chaîne de caractères")

M = "wagon"
count = 0

for i in T:
    if i in ["a", "e", "i", "o", "u","y","w"]:
        count +=1

if count > 0:
    prc = (count / len(T)) * 100
    print(f"Pourcentage de voyelles : {prc:.2f} %")

if M in T:
    print(f"La chaine {M} est bien une sous chaine de ({T}) et l'indice de la première occurence {T.find(M)}")
else:
    print("aucune occurence")

