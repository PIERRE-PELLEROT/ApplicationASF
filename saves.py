# Créé par PIERRE.PELLEROT, le 23/12/2023 en Python 3.7

from pickle import dump, load


def save(tournament):
    file = open('ESS.txt', 'wb')
    dump(tournament, file)
    file.close()
    print('ok')

def load_tournament():
    file = open('ESS.txt', 'rb')
    x = load(file)
    return x

#load_tournament()