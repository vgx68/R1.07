notes = 0
coef = 0
compteur = 0
compteurnote = 0
list_notes = []

for i in range(0,5):
    s1 = (str(input(f"Note du module {compteur+1} et coef du module : ")))
    s2 = s1.split(" ")
    s3 = s2[0]
    s4 = s2[1]

    list_notes.append(float(s3))
    compteur += 1
    notes += float(s3) * float(s4)
    coef += float(s4)

moyenne = notes / coef

if moyenne > 10 and min(list_notes) >= 8:
    print("Vous êtes admis")
else:
    print("Vous n'êtes pas admis")

for note in list_notes:
    if note < 8:
        compteurnote += 1

print(f"Vous avez eu {compteurnote} notes inferieures à 8")
print (f"Votre moyenne est de {moyenne}")
