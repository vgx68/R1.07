# Exemple liste de dictionnaire:
etudiants = [
 {
  "numero": "e26145",
  "nom": "WEBER",
  "prenom": "Sophie",
  "groupe": "RT13",
  "notes": [13.0, 15.4, 12.7],
  "adresse": {"commune": "Thann", "CP": 68800}
 },
 {
  "numero": "e26218",
  "nom": "BENALI",
  "prenom": "Yanis",
  "groupe": "RT12",
  "notes": [11.4, 9.3, 14.5],
  "adresse": {"commune": "Mulhouse", "CP": 68100}
 },
 {
  "numero": "e26308",
  "nom": "KOLENKO",
  "prenom": "Anna",
  "groupe": "RT11",
  "notes": [18.3, 17.2, 19.2, 16.4],
  "adresse": {"commune": "Colmar", "CP": 68000}
 }
]

print(etudiants[2])
print(type(etudiants[2]))
print(etudiants[2]['notes'])
print(type(etudiants[2]['notes']))

notes_3 = etudiants[2]['notes']
print(notes_3)
print(notes_3[1])

print(etudiants[2]['notes'][1])

# dico_2 = etudiants[1]
# print(dico_2)
# print(type(dico_2))
# print(dico_2['nom'])
# print(etudiants[1]['nom'])

for etudiant in etudiants:
    print(etudiant)
    print(etudiant['adresse'])
    print(etudiant['adresse']['commune'])
    print(f"Etudiant : {etudiant['nom']} a pour CP {etudiant['adresse']['CP']}")