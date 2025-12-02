"""Fisier genarari echipe"""


import random

def extrage_pooluri(lista, x):
    pooluri = []
    lista_copy = lista[:]

    while len(lista_copy) >= x:
        grup = random.sample(lista_copy, x)
        pooluri.append(grup)
        for elem in grup:
            lista_copy.remove(elem)


    print("Pooluri extrase:")
    for i, pool in enumerate(pooluri, start=1):
        print(f"Pool {i}: {pool}")

    if lista_copy:
        print("\nElemente rămase (mai puține decât x):", lista_copy)
    else:
        print("\nNu au rămas elemente.")


lista = ['Valentin Dan',
'Daniel Calin',
'Mihai Dumitru',
'Constantin Caciuleanu',
'Alexandru Goga',
'Eliza Dascalu',
'Viorel Ene',
'Cristina Nedelcu',
'Iulian Mirica',
'Adrian Oprea',
'Raul Pasca',
'Robert Mizileanu',
'Madalina Sburlea',
'Florin Dan',
'Andrei Gusa',
'Alexandru Bruchental',
'Laurentiu Beizadea',
'Cristinel Ilie',
'Alexandru Nica',
'Cristian Voica',
'Daniel Brotacel']
x = 6
extrage_pooluri(lista, x)

