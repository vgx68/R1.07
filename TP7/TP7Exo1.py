def vendu_val(dico):
    return sum(dico.values())


def vend(dico):
    vente_max = 0
    vendeurs_gagnant = []

    for vendeur, vente in dico.items():
        if vente > vente_max:
            vente_max = vente
            vendeurs_gagnant = [vendeur]  # On réinitialise la liste avec ce vendeur
        elif vente == vente_max:
            vendeurs_gagnant.append(vendeur)  # On ajoute le vendeur à égalité

    return vendeurs_gagnant, vente_max


ventes = {"Dupont": 14, "Hervy": 19, "Geoffroy": 21, "Layec": 21}

print(f"Ventes totales : {vendu_val(ventes)}")
print(vend(ventes))