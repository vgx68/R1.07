car = str(input("Entrez un mot ou une phrase: "))

car = car.lower()
chaine_epuree = ""

for lettre in car:
    if lettre.isalpha():
        chaine_epuree += lettre
    else:
        print("Caractère non alphabétique supprimé")

if chaine_epuree == chaine_epuree[::-1]:
    print("La chaîne est un palindrome")
else:
    print("La chaîne n'est pas un palindrome")  