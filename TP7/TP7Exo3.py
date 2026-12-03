def lis(dico):
    occu = {}

    for n in noms:
        for l in n.lower():
            if l.isalpha():
                if l in occu.keys():
                    occu[l] +=1
                else:
                    occu[l] = 1
        return dict(sorted(occu.items()))

noms = ["Alice","Bob","Charlie"]
resultat = lis(noms)
print(resultat)