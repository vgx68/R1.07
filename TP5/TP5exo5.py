salaire_horaire = float(input("Entrez votre salaire horaire : "))
heures = float(input("Entrez le nombre d'heures travaillées : "))

salaire_brut = salaire_horaire * heures
print(salaire_brut)

while True: 
    if heures > 160 and heures <= 200:
        salaire_brut = salaire_brut * 1.25
        print(f"Votre salaire brut avec majoration de 25% sur les heures supplémentaires est de {salaire_brut} euros.")
        break
    elif heures > 200:
        salaire_brut = salaire_brut * 1.5
        print(f"Votre salaire brut avec majoration de 50% sur les heures supplémentaires est de {salaire_brut} euros.")
        break
    else:
        print(f"Votre salaire brut est de {salaire_brut} euros.")
        break