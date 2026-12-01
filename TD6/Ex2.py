equipement = "SW_01"
debit= 987.654321
nb_paquets = 123456789
taux_perte = 0.036958

print(f'Equipement: {equipement}')
print(f'Debit: {debit:.2f}')
print(f'Taux Perte: {taux_perte:.2%}')
print(f'Nb Paquets: {nb_paquets}')
print(f'Nb Paquets: {nb_paquets:,}')
print(f'Nb Paquets: {nb_paquets:_}')
print(f'Nb Paquets: *{nb_paquets:>20}*')
print(f'Nb Paquets: *{nb_paquets:^20}*')
print(f'Nb Paquets: *{nb_paquets:<20}*')