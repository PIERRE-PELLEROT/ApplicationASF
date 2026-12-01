# Créé par PIERRE.PELLEROT, le 29/10/2023 en Python 3.7
from pickle import *
import os

def save(events):
    event_list = list(events.keys())
    for  i in range( len (event_list)):
        event = events[event_list[i]]

        file = open('Saves/'+event_list[i]+'.txt', 'wb')
        if event== None or event == 0:

            dump(event, file)
        else:
            lst = [
            event.name,
            event.team,
            event.competition,
            event.day,
            event.date,
            event.hour,
            event.location,
            event.adress,
            event.opponent,
            event.num_opponent,
            event.score
            ]
            dump(lst, file)


def load_events(home, event_list):
    list_files = os.listdir('Saves')
    for  i in range(len(list_files)):
        if list_files[i] != 'Opponent.txt':
            file = open('Saves/'+list_files[i], 'rb')
            info = load(file)
            if info == None or info == 0:

                event_list[list_files[i][:-4]] = info

            else:
                home.load_events(list_files[i][:-4], info)

def save_opponents(opponent):
    file = open('Saves/Opponent.txt', 'wb')
    dump(opponent, file)

def load_opponents():
    file = open('Saves/Opponent.txt', 'rb')
    return load(file)


