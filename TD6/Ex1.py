while True :
    data = int(input("L'entier doit être différent de -1, 0 et 1 : "))
    if data != -1 and data != 0 and data != 1:
        print(f'La valeur saisie est correcte et vaut : {data}')
        break
    else :
        print("la valeur n'est pas valide, a resaisir :")