def lis(dico):
    occu = {}

    for n in noms:
        for l in n.lower():
            if l.isalpha():
                if l in occu.keys():
                    occu[l] +=1  # Plusieurs fois la lettre apparaît
                else:
                    occu[l] = 1  # Si la clé n'a pas été créer
        return dict(sorted(occu.items()))

noms = ["Alice","Bob","Charlie"]
resultat = lis(noms)
print(resultat)