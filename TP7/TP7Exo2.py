def creer_dic(chaine):
    etudiants = {}

    lignes = chaine.split("\n")

    for ligne in lignes:
        l = ligne.strip().split(";")
        etudiants[l[0]] = l[1] + " " + l[2]
        # numero, nom, prenom = ligne.strip().split(";")
        # etudiants[numero] = prenom + " " + nom

    return etudiants

chaine_etudiants = """213615200;BESNIER;JEAN 
213565488;DUPOND;MARC 
214665555;DURAND;JULIE"""

print(creer_dic(chaine_etudiants))