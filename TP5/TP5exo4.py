argent = float(input("Entrez le montant d'argent que vous avez : "))

valeurs = [100, 50, 10, 2, 1]

for valeur in valeurs:
    nb = argent // valeur
    argent = argent % valeur
    print(f"Vous avez {nb} billets/pièces de {valeur} euros.")