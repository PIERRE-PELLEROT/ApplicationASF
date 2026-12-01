# Créé par PIERRE.PELLEROT, le 28/09/2023 en Python 3.7
from methode import *
import draw
import sauvegarde
import time

from tkinter import *
from tkinter import messagebox
Tk().wm_withdraw() #to hide the main window


team = {
    'U7': ['U7 Plateau', 'friendly', 'ASF'],
    'U9': ['U9 Plateau', 'friendly', 'ASF'],
    'U11 Oizé-Cérans A': ['U11 DEP', 'friendly', 'Oizé-Cérans A'],
    'U11 Oizé-Cérans B': ['U11 SEC', 'friendly', 'Oizé-Cérans B'],
    'U11 Oizé-Cérans C': ['U11 SEC', 'friendly', 'Oizé-Cérans C'],
    'U13 Oizé-Cérans A': ['U13 D2', 'championship', 'Oizé-Cérans A'],
    'U13 Oizé-Cérans B': ['U13 D3', 'championship', 'Oizé-Cérans B'],
    'U15 Oizé-Cérans A': ['U15 D2', 'championship', 'Oizé-Cérans A'],
    'U15 Oizé-Cérans B': ['U15 D3', 'championship', 'Oizé-Cérans B'],
    'Foot à 7': ['Foot Loisir D2', 'championship', 'ASF'],
    'Sénior A': ['D2', 'championship', 'ASF'],
    'Sénior B': ['D4', 'championship', 'ASF'],
}
adress = 'CERANS' #RUE DU PETIT TRAIN - 72
opponent = {
    'US Guécélard':['GUECELARD'],#CHEMIN DU DAUPHIN - 72
    'US Oizé':['OIZE'],#RUE DU CLOS BOUGAS - 72
    'US Arnage': ["ARNAGE"],#RUE DES COLLEGES - 72
    'Le Mans Villaret':["LE MANS"],#313 rue d'Isaac - 72
    'Le Mans FC':["LE MANS"],#STADE RENÉ FOUQUET - 72
    "Le Mans Gazelec": ['LE MANS'],
    'Ecommoy FC': ['ECOMMOY'],
    'Sablé FC': ['SABLE'],
    'La Suze-Roezé FC': ['LA SUZE'],
    'COLSG': ['LAIGNE EN BELIN'],
    'ES Moncé':['MONCE EN BELIN'],
    "ES Yvré L'Evêque": ["YVRE L'EVEQUE"],
    "GJ Aune": ['PONTVALLAIN'],
    "US Villaines Malicorne": ['MALICORNE'],
    'Loir et Berce': ['LUCEAU'],
    'US Saint-Ouen': ['ST OUEN EN BELIN'],
    'Château du Loir': ['CHATEAU DU LOIR'],
    'VF Mayet': ['MAYET'],
    'Pontvallain': ['PONTVALLAIN'],
    'USN Spay': ['SPAY'],
    'ASMT': ['MULSANNE'],

}
opponent = sauvegarde.load_opponents()
#print(opponent)
class Home:

    def __init__(self, SCR_SIZE):
        self.SCR_SIZE = SCR_SIZE
        self.inputs = {}

        self.events = []
        self.events_converted = []
        self.events = {
        'U7': None,
        'U9': None,
        'U11 Oizé-Cérans A': None,
        'U11 Oizé-Cérans B': None,
        'U11 Oizé-Cérans C': None,
        'U13 Oizé-Cérans A': None,
        'U13 Oizé-Cérans B': None,
        'U15 Oizé-Cérans A': None,
        'U15 Oizé-Cérans B': None,
        'Foot à 7': None,
        'Sénior A': None,
        'Sénior B': None,
        }

        self.creating_event = False

    def step(self, screen):
        if self.creating_event:

            self.events[self.event_creating].step(screen)

        else:
            if self.inputs['escape'] or self.inputs['quit']:
                self.running = False
                sauvegarde.save(self.events)
                sauvegarde.save_opponents(opponent)
            if self.inputs['p']:
                sauvegarde.load_events(self, self.events)

            self.draw(screen)
            lst_events = list(self.events.keys())
            for i in range(len(lst_events)):

                if click_in(self.inputs['click_gauche'], self.button_events[i][0]):

                    self.creating_event = True
                    self.event_creating = lst_events[i]
                    if self.events[lst_events[i]] == None or self.events[lst_events[i]] == 0:
                        self.events[lst_events[i]] = Event(self, lst_events[i])

                        self.add_event(self.events[lst_events[i]])
                if click_in(self.inputs['click_gauche'], self.button_events[i][1]):
                    self.events[lst_events[i]] = 0

            if click_in(self.inputs['click_gauche'], self.export_btn):
                self.convert_event()
            if click_in(self.inputs['click_gauche'], self.reset_btn):
                self.events = {
                'U7': None,
                'U9': None,
                'U11 Oizé-Cérans A': None,
                'U11 Oizé-Cérans B': None,
                'U11 Oizé-Cérans C': None,
                'U13 Oizé-Cérans A': None,
                'U13 Oizé-Cérans B': None,
                'U15 Oizé-Cérans A': None,
                'U15 Oizé-Cérans B': None,
                'Foot à 7': None,
                'Sénior A': None,
                'Sénior B': None,
                }

            """self.creating_event = True
                self.add_event()
            if click_in(self.inputs['click_gauche'], self.score_btn):
                print('score')
            if click_in(self.inputs['click_gauche'], self.remove_btn):
                print('remove')
            if self.inputs["x"]:
                self.convert_event()
                draw.export_img(self.events_converted)"""


    def draw(self, screen):
        screen.fill((200,20,20))
        lst_events = list(self.events.keys())
        num_by_line = len(lst_events)//4
        num_by_column = len(lst_events)//num_by_line
        width = self.SCR_SIZE[0]//(num_by_line*2+1)
        height = self.SCR_SIZE[1]//(num_by_column* 2 + 1)

        pos = [width, height]
        size = [width, height]
        size_text = 30
        colonne(screen, (0, self.SCR_SIZE[1]-100),(100))

        self.button_events=[]
        for j in range(num_by_column):
            for i in range(num_by_line):
                self.button_events.append([button(screen, lst_events[j*num_by_line + i],
                        (pos[0], pos[1], size[0], size[1]),size_text = size_text,
                        border = 1),
                        button(screen, 'R',
                        (pos[0] + int(size[0]/4*3), pos[1] + size[1],
                        int(size[0]/4+1), size[1]//2), border = 1)])
                if self.events[lst_events[j*num_by_line + i]] == None:
                    color = (255,50,50)
                elif self.events[lst_events[j*num_by_line + i]] == 0:
                    color = ORANGE
                else:
                    color = GREEN
                rect(screen, (pos[0], pos[1]+size[1]), (int(size[0]/4*3), size[1]//2), color, 1)


                pos[0] += size[0] * 2
            pos[1] += size[1] * 2
            pos[0] -= size[0] * 2 * num_by_line

        dim = [self.SCR_SIZE[0]-64, self.SCR_SIZE[1]-64, 64,64]
        self.export_btn= button(screen, '->', dim, border= 1)
        dim = [0, 0, 64, 64]
        self.reset_btn = button(screen, 'Rst', dim, border = 1)


    def add_event(self, event):
        event.team = team[event.name][2]
        if team[event.name][1] == 'friendly':
            event.opponent = [None, None, None]
            event.num_opponent = ['1', '1', '1']
        event.competition = team[event.name][0]

    def convert_event(self):
        error = False
        lst_events = list(self.events.keys())
        for i in range(len(lst_events)):
            if self.events[lst_events[i]] == None:
                error = True

        if not error:
            #if self.events['U7'] != 0 or self.events['U9'] != 0:
            """if self.events['U7'] == 0:
                i='U9'
            elif self.events['U9'] == 0:
                i='U7'
            if self.events['U7'] != 0 and self.events['U9'] != 0:"""
            i='U7'
            event_U7 = {
            'local': "",
            'visitors':'',
            'date':'',
            'championship':team[i][0],
            'score':'-'
            }
            if self.events[i] != 0:
                if self.events[i].location == 1:
                    event_U7['local'] = self.events[i].team

                    event_U7['visitors'] = ""
                    if self.events[i].opponent[0] != None:
                        event_U7['visitors'] += self.events[i].opponent[0]
                    if self.events[i].opponent[1] != None and self.events[i].opponent[1] != self.events[i].opponent[0]:
                        event_U7['visitors'] += '/' +self.events[i].opponent[1]
                    if self.events[i].opponent[2] != None and self.events[i].opponent[1] != self.events[i].opponent[2]:
                        event_U7['visitors'] += '\n' + self.events[i].opponent[2]
                else:
                    event_U7['local'] = ""
                    if self.events[i].opponent[0] != None:
                        event_U7['local'] += self.events[i].opponent[0]
                    if self.events[i].opponent[1] != None and self.events[i].opponent[1] != self.events[i].opponent[0]:
                        event_U7['local'] += '/' + self.events[i].opponent[1]
                    if self.events[i].opponent[2] != None and self.events[i].opponent[1] != self.events[i].opponent[0]:
                        event_U7['local'] += '\n' + self.events[i].opponent[2]
                    event_U7['visitors'] = self.events[i].team


                txt_date = ""
                for j in range(5):
                    txt_date += self.events[i].date[j]
                txt_date += ' - '
                for j in range(len(self.events[i].hour)):
                    txt_date += self.events[i].hour[j]
                txt_date += ' - ' +self.events[i].adress
                event_U7['date'] = txt_date
                event_U7['championship'] = self.events[i].competition
                event_U7['score'] = self.events[i].score

            i='U9'

            event_U9 = {
            'local': "",
            'visitors':'',
            'date':'',
            'championship':team[i][0],
            'score':'-'
            }
            if self.events[i] != 0:
                if self.events[i].location == 1:
                    event_U9['local'] = self.events[i].team

                    event_U9['visitors'] = ""
                    if self.events[i].opponent[0] != None:
                        event_U9['visitors'] += self.events[i].opponent[0]
                    if self.events[i].opponent[1] != None:
                        event_U9['visitors'] += '/' + self.events[i].opponent[1]
                    if self.events[i].opponent[2] != None:
                        event_U9['visitors'] += '\n' + self.events[i].opponent[2]
                else:
                    event_U9['local'] = ""
                    if self.events[i].opponent[0] != None:
                        event_U9['local'] += self.events[i].opponent[0]
                    if self.events[i].opponent[1] != None:
                        event_U9['local'] += '/' + self.events[i].opponent[1]
                    if self.events[i].opponent[2] != None:
                        event_U9['local'] += '\n' + self.events[i].opponent[2]
                    event_U9['visitors'] = self.events[i].team

                txt_date = ""
                for j in range(5):
                    txt_date += self.events[i].date[j]
                txt_date += ' - '
                for j in range(len(self.events[i].hour)):
                    txt_date += self.events[i].hour[j]
                txt_date += ' - ' +self.events[i].adress
                event_U9['date'] = txt_date
                event_U9['championship'] = self.events[i].competition
                event_U9['score'] = self.events[i].score
            draw.export_img([event_U7, event_U9], 'U7-U9')

            def create_event_u11(self, name):
                event = {
                'local': "",
                'visitors':'',
                'date':'',
                'championship':team[name][0],
                'score':'-'
                }
                if self.events[name] != 0:
                    if self.events[name].location ==  1:
                        event['local'] = self.events[name].team
                        if self.events[name].opponent[0] != None:
                            event['visitors'] += self.events[name].opponent[0] +' '+ self.events[name].num_opponent[0]
                        if self.events[name].opponent[1] != None:
                            if self.events[name].opponent[0] == self.events[name].opponent[1]:
                                event['visitors'] += '/'+ self.events[name].num_opponent[1]
                            else:
                                event['visitors'] += ' / ' +self.events[name].opponent[1] +' '+ self.events[name].num_opponent[1]
                        if self.events[name].opponent[2] != None:
                            if self.events[name].opponent[2] == self.events[name].opponent[1]:
                                event['visitors'] += '/'+ self.events[name].num_opponent[2]
                            else:
                                event['visitors'] += '\n' + self.events[name].opponent[2] +' '+ self.events[name].num_opponent[2]
                    else:
                        event['visitors'] = self.events[name].team
                        if self.events[name].opponent[0] != None:
                            event['local'] += self.events[name].opponent[0] +' '+ self.events[name].num_opponent[0]
                        if self.events[name].opponent[1] != None:
                            if self.events[name].opponent[0] == self.events[name].opponent[1]:
                                event['local'] += '/'+ self.events[name].num_opponent[1]
                            else:
                                event['local'] += ' / ' +self.events[name].opponent[1] +' '+ self.events[name].num_opponent[1]
                        if self.events[name].opponent[2] != None:
                            if self.events[name].opponent[2] == self.events[name].opponent[1]:
                                event['local'] += '/'+ self.events[name].num_opponent[2]
                            else:
                                event['local'] += '\n' + self.events[name].opponent[2] +' '+ self.events[name].num_opponent[2]

                    txt_date = ""
                    for j in range(5):
                        txt_date += self.events[name].date[j]
                    txt_date += ' - '
                    for j in range(len(self.events[name].hour)):
                        txt_date += self.events[name].hour[j]
                    txt_date += ' - ' +self.events[name].adress
                    event['date'] = txt_date
                    event['championship'] = self.events[name].competition
                    event['score'] = self.events[name].score

                return event

            event_U11 =[]
            event_U11.append(create_event_u11(self, 'U11 Oizé-Cérans A'))
            event_U11.append(create_event_u11(self, 'U11 Oizé-Cérans B'))
            event_U11.append(create_event_u11(self, 'U11 Oizé-Cérans C'))
            #if len(event_U11)>=1:
            draw.export_img(event_U11, 'U11')

            def create_event(self, name):
                event = {
                'local': "",
                'visitors':'',
                'date':'',
                'championship':team[name][0]
                }
                if self.events[name] != 0:
                    if self.events[name].location ==  1:
                        event['local'] = self.events[name].team
                        event['visitors'] = self.events[name].opponent +' '+ self.events[name].num_opponent
                    else:
                        event['visitors'] = self.events[name].team
                        event['local'] += self.events[name].opponent +' '+ self.events[name].num_opponent
                    txt_date = ""
                    for j in range(5):
                        txt_date += self.events[name].date[j]
                    txt_date += ' - '
                    for j in range(len(self.events[name].hour)):
                        txt_date += self.events[name].hour[j]
                    txt_date += ' - ' +self.events[name].adress
                    event['date'] = txt_date
                    event['championship'] = self.events[name].competition
                    event['score'] = self.events[name].score

                return event
            event_U13 = []
            event_U13.append(create_event(self, 'U13 Oizé-Cérans A'))
            event_U13.append(create_event(self, 'U13 Oizé-Cérans B'))
            #if len(event_U13)>=1:
            draw.export_img(event_U13, 'U13')

            event_U15 = []
            event_U15.append(create_event(self, 'U15 Oizé-Cérans A'))
            event_U15.append(create_event(self, 'U15 Oizé-Cérans B'))
            #if len(event_U15)>=1:
            draw.export_img(event_U15, 'U15')

            event_senior = []
            event_senior.append(create_event(self, 'Sénior A'))
            event_senior.append(create_event(self, 'Sénior B'))
            event_senior.append(create_event(self, 'Foot à 7'))
            draw.export_img(event_senior, 'SENIORS')

        else:
            messagebox.showerror("Erreur !", "Un événement n'est pas renseigné!")

    def load_events(self, name, list_info):
        self.events[name] = Event(self, name)
        self.events[name].team = list_info[1]
        self.events[name].competition = list_info[2]
        self.events[name].day = list_info[3]
        self.events[name].date = list_info[4]
        self.events[name].hour = list_info[5]
        self.events[name].location = list_info[6]
        self.events[name].adress = list_info[7]
        self.events[name].opponent = list_info[8]
        self.events[name].num_opponent = list_info[9]
        self.events[name].score = list_info[10]


class Event:

    def __init__(self, home, name: str):

        self.home = home
        self.name = name
        self.SCR_SIZE = home.SCR_SIZE
        self.choosing_team = False
        self.team = None
        self.competition = 'Compétition'
        self.writting_competition = False
        self.team_part = 0
        self.writting_day = False
        self.day = 'J'
        self.writting_date = False
        self.date = ['.', '.', '/', '.', '.']
        self.writting_hour = False
        self.hour = ['.', '.', ':', '.', '.']
        self.writting_location = False
        self.adress = adress
        self.location = 1
        self.writting_num_opponent = False
        self.num_opponent = '1'
        self.writting_num_opponent_id = None
        self.score = '-'
        self.writting_score = False

        self.choosing_opponent = False
        self.opponent = None

        self.adding_opponent = False
    def step(self, screen):
        self.draw(screen)
        if self.home.inputs['escape']:
            x = messagebox.askokcancel('Attention',
'Si vous quittez cet événement, toutes ses données seront supprimées. Voulez-vous continuer ?',
default = messagebox.CANCEL)
            if x:
                self.home.creating_event = False
                self.home.events[self.name] = None

        if self.choosing_team:
            for i in range(len(self.choose_team_btn)):
                if click_in(self.home.inputs['click_gauche'], self.choose_team_btn[i][0]):
                    self.choosing_team = False
                    self.name = self.choose_team_btn[i][1]
                    self.competition = team[self.name][0]
                    self.team = team[self.name][2]
                    if team[self.name][1] == 'friendly':
                        self.opponent = [None, None, None]
            if click_in(self.home.inputs['click_gauche'], self.btn_more):
                if self.team_part > 0:
                    self.team_part -= 1
            if click_in(self.home.inputs['click_gauche'], self.btn_less):
                if self.team_part < len(team.keys()) - 6:
                    self.team_part += 1

        elif self.writting_day:
            if self.home.inputs['touche_presse'] != "" and self.home.inputs['touche_presse'].isnumeric():
                self.day += self.home.inputs['touche_presse']
            if self.home.inputs["enter"] or self.home.inputs['click_gauche']:
                self.writting_day = False
            if self.home.inputs["backspace"] and len(self.day) > 1:
                self.day = self.day[:-1]

        elif self.writting_location:

            if self.home.inputs['touche_presse'] != "" and (
                                self.home.inputs['touche_presse'].isalnum() or
                                self.home.inputs['touche_presse'] == ' ' or
                                self.home.inputs['touche_presse'] == '-') :

                self.adress += self.home.inputs['touche_presse']
            if self.home.inputs["enter"] or self.home.inputs['click_gauche']:
                self.writting_location = False
            if self.home.inputs["backspace"] and len(self.adress) >= 1:
                self.adress = self.adress[:-1]

        elif self.writting_date:
            if self.home.inputs['touche_presse'] != "" and self.home.inputs['touche_presse'].isnumeric():
                for i in range(len(self.date)):
                    if self.date[i] == '.':
                        self.date[i] = self.home.inputs['touche_presse']
                        break

            if self.home.inputs["enter"] or self.home.inputs['click_gauche']:
                self.writting_date = False

            if self.home.inputs["backspace"] and self.date[0] != '.':
                did = False
                for i in range(len(self.date)):
                    if self.date[i] == '.':
                        if self.date[i - 1] != '/':
                            self.date[i - 1] = '.'
                            did = True
                            break
                        else:
                            self.date[i - 2] = '.'
                            did = True
                            break
                if not did:
                    self.date[-1] = '.'

        elif self.writting_hour:
            if self.home.inputs['touche_presse'] != "" and self.home.inputs['touche_presse'].isnumeric():
                for i in range(len(self.hour)):
                    if self.hour[i] == '.':
                        self.hour[i] = self.home.inputs['touche_presse']
                        break
            if self.home.inputs["enter"] or self.home.inputs['click_gauche']:
                self.writting_hour = False
            if self.home.inputs["backspace"] and self.hour[0] != '.':
                did = False
                for i in range(len(self.hour)):
                    if self.hour[i] == '.':
                        if self.hour[i - 1] != ':':
                            self.hour[i - 1] = '.'
                            did = True
                            break
                        else:
                            self.hour[i - 2] = '.'
                            did = True
                            break
                if not did:
                    self.hour[-1] = '.'
        elif self.writting_competition:
            if self.home.inputs['touche_presse'] !='' and self.home.inputs['touche_presse'].isalnum():
                self.competition += self.home.inputs['touche_presse']
            if self.home.inputs['touche_presse'] ==' ':
                self.competition += self.home.inputs['touche_presse']
            if self.home.inputs["enter"] or self.home.inputs['click_gauche']:
                self.writting_competition = False
            if self.home.inputs["backspace"] and len(self.competition) >0:
                self.competition = self.competition[:-1]

        elif self.writting_score:
            if self.home.inputs['touche_presse'] !='' and self.home.inputs['touche_presse'].isalnum():
                self.score += self.home.inputs['touche_presse']
            if self.home.inputs['touche_presse'] in ['/', '-', ' ']:
                self.score += self.home.inputs['touche_presse']
            if self.home.inputs["enter"] :
                self.score += '\n'
            if self.home.inputs['click_gauche']:
                self.writting_score = False
            if self.home.inputs["backspace"] and len(self.score) >0:
                self.score = self.score[:-1]

        elif self.writting_num_opponent:
            if team[self.name][1] == 'friendly':
                if self.home.inputs['touche_presse'] != "" and self.home.inputs['touche_presse'].isnumeric():
                    self.num_opponent[self.writting_num_opponent_id] += self.home.inputs['touche_presse']
                if self.home.inputs["enter"] or self.home.inputs['click_gauche']:
                    self.writting_num_opponent = False
                    self.writting_num_opponent_id = None
                if self.home.inputs["backspace"] and self.num_opponent != '':
                    self.num_opponent[self.writting_num_opponent_id] = self.num_opponent[self.writting_num_opponent_id][:-1]
            else:
                if self.home.inputs['touche_presse'] != "" and self.home.inputs['touche_presse'].isnumeric():
                    self.num_opponent += self.home.inputs['touche_presse']
                if self.home.inputs["enter"] or self.home.inputs['click_gauche']:
                    self.writting_num_opponent = False
                if self.home.inputs["backspace"] and self.num_opponent != '':
                    self.num_opponent = self.num_opponent[:-1]


        elif self.choosing_opponent:
            self.search_opponent(screen)
        else:

            if click_in(self.home.inputs["click_gauche"], self.validate_btn):
                if team[self.name][1] == 'friendly':

                    if self.hour != ['.', '.', ':', '.', '.']:
                        if self.opponent != [None,None,None]:
                            if self.date != ['.', '.', '/', '.', '.']:
                                self.home.creating_event = False


                            else:
                                messagebox.showerror('Erreur !',"Vous devez renseignez la date du match!")
                        else:
                            messagebox.showerror('Erreur !',"Vous devez renseignez les adversaires !")

                    else:
                        messagebox.showerror('Erreur !',"Vous devez renseignez l'heure du match!")
                else:
                    if self.day != 'J':
                        if self.hour != ['.', '.', ':', '.', '.']:
                            if self.opponent != None:
                                if self.date != ['.', '.', '/', '.', '.']:
                                    self.home.creating_event = False
                                    if opponent[self.opponent] == [] and self.location == 2:
                                        opponent[self.opponent] = self.adress
                                else:
                                    messagebox.showerror('Erreur !',"Vous devez renseignez la date du match!")
                            else:
                                messagebox.showerror('Erreur !',"Vous devez renseignez les adversaires !")

                        else:
                            messagebox.showerror('Erreur !',"Vous devez renseignez l'heure du match!")
                    else:
                        messagebox.showerror('Erreur !',"Vous devez renseignez la journée du championnat!")


            if click_in(self.home.inputs['click_gauche'], self.team_btn):
                self.choosing_team = True
            if team[self.name][1] != 'friendly':
                if click_in(self.home.inputs['click_gauche'], self.day_btn):
                    self.writting_day = True
            if click_in(self.home.inputs['click_gauche'], self.date_btn):
                self.writting_date = True
            if click_in(self.home.inputs['click_gauche'], self.hour_btn):
                self.writting_hour = True
            if click_in(self.home.inputs['click_gauche'], self.location_btn):
                self.writting_location = True
            elif click_in(self.home.inputs['click_gauche'], self.competition_btn):
                self.writting_competition = True
            if self.name!=None:
                if team[self.name][1] == 'friendly':
                    for i in range(len(self.opponent_btn)):
                        if click_in(self.home.inputs['click_gauche'], self.opponent_btn[i]):
                            self.choosing_opponent = True
                            self.choosing_opponent_id = i
                    for i in range(len(self.num_opponent_btn)):
                        if click_in(self.home.inputs['click_gauche'], self.num_opponent_btn[i]):
                            self.writting_num_opponent = True
                            self.writting_num_opponent_id = i
                            self.num_opponent[self.writting_num_opponent_id] = ''
                    self.opponent_part = 0
                elif click_in(self.home.inputs['click_gauche'], self.opponent_btn):
                    self.choosing_opponent = True
                    self.opponent_part = 0
                elif click_in(self.home.inputs['click_gauche'], self.num_opponent_btn):
                    self.writting_num_opponent = True
                    self.num_opponent = ''
            elif click_in(self.home.inputs['click_gauche'], self.opponent_btn):
                self.choosing_opponent = True
            if click_in(self.home.inputs['click_gauche'], self.home_away_btn[0]):
                self.location = 1
                self.adress = adress
            elif click_in(self.home.inputs['click_gauche'], self.home_away_btn[1]):
                self.location = 2
                self.adress = ''
                if team[self.name][1] == 'friendly':
                    if self.opponent[0] != None:
                        self.adress = opponent[self.opponent[0]][0]
                elif self.opponent != None:
                    if len(opponent[self.opponent]) > 0:
                        self.adress = opponent[self.opponent][0]
            elif click_in(self.home.inputs['click_gauche'], self.btn_score):
                self.writting_score = True
                self.score = ''


    def draw(self, screen):

        screen.fill(WHITE)

        pos_team_choice = [int(self.SCR_SIZE[0] / 15), int(self.SCR_SIZE[1] / 10)]
        size_team_choice = [int(self.SCR_SIZE[0] * 4 / 15), int(self.SCR_SIZE[1] / 10)]
        self.team_btn = pos_team_choice + size_team_choice
        if self.name == None:
            self.team_btn = button(screen, 'Equipe:', self.team_btn, border = 1)
        else:
            self.team_btn = button(screen, self.name, self.team_btn, border = 1)


        size_validate = [int(self.SCR_SIZE[0] * 3 / 15), int(self.SCR_SIZE[1] / 10)]
        pos_validate = [ int(self.SCR_SIZE[0] / 2 - size_validate[0]/2),
                         int(self.SCR_SIZE[1]- size_validate[1])]
        dim_validate = pos_validate + size_validate
        self.validate_btn = button(screen, 'Valider', dim_validate, border = 1)

        pos_competition = [int(self.SCR_SIZE[0] * 6 / 15), int(self.SCR_SIZE[1] / 10)]
        size_competition = [int(self.SCR_SIZE[0] * 4 / 15), int(self.SCR_SIZE[1] / 10)]
        dim_competition = pos_competition + size_competition
        color = WHITE
        if self.writting_competition:
            color = BLUE
        self.competition_btn = button(screen, self.competition, dim_competition, color, border = 1)

        if team[self.name][1] != 'friendly':
            pos_day = [int(self.SCR_SIZE[0] * 11 / 15), int(self.SCR_SIZE[1] / 10)]
            size_day = [int(self.SCR_SIZE[0] * 2 / 15), int(self.SCR_SIZE[1] / 10)]
            dim_day = pos_day + size_day
            if self.writting_day:
                color = BLUE
            else:
                color = WHITE
            self.day_btn = button(screen, self.day, dim_day, color, border = 1)

        pos_date = [int(self.SCR_SIZE[0] / 15), int(self.SCR_SIZE[1] * 3 / 10)]
        size_date = [int(self.SCR_SIZE[0] * 3 / 15), int(self.SCR_SIZE[1] / 10)]
        dim_date = pos_date + size_date
        button(screen, "Date:", dim_date, border = 1)

        pos_date[0] += size_date[0]
        size_date = [int(self.SCR_SIZE[0] * 4 / 15), int(self.SCR_SIZE[1] / 10)]
        dim_date = pos_date + size_date
        date=''
        for i in range(len(self.date)):
            date += self.date[i]
        if self.writting_date:
            color = BLUE
        else:
            color = WHITE
        self.date_btn = button(screen, date, dim_date, color, border = 1)

        pos_hour = [int(self.SCR_SIZE[0] * 9 / 15), int(self.SCR_SIZE[1] * 3 / 10)]
        size_hour = [int(self.SCR_SIZE[0] * 2 / 15), int(self.SCR_SIZE[1] / 10)]
        dim_hour = pos_hour + size_hour
        button(screen, 'Heure', dim_hour, border = 1)

        pos_hour[0] += size_hour[0]
        size_hour = [int(self.SCR_SIZE[0] * 3 / 15), int(self.SCR_SIZE[1] / 10)]
        dim_hour = pos_hour + size_hour
        hour = ''
        for i in range(len(self.hour)):
            if self.hour[i] == ':':
                hour += ' '
            hour += self.hour[i]
            if self.hour[i] == ':':
                hour += ' '
        if self.writting_hour:
            color = BLUE
        else:
            color = WHITE
        self.hour_btn = button(screen, hour, dim_hour, color, border = 1)

        pos_location = [int(self.SCR_SIZE[0] / 15), int(self.SCR_SIZE[1] * 5 / 10)]
        size_location = [int(self.SCR_SIZE[0] * 2 / 15), int(self.SCR_SIZE[1] / 10)]
        dim_location = pos_location + size_location
        button(screen, 'Lieu:', dim_location, border = 1)

        pos_location[0] += size_location[0]
        size_location[0] = int(self.SCR_SIZE[0] * 8 / 15)
        dim_location = pos_location + size_location
        if self.writting_location:
            color = BLUE
        else:
            color = WHITE
        self.location_btn = button(screen, self.adress, dim_location, color, border = 1)
        self.home_away_btn = [None,None]
        pos_location[0] += size_location[0]
        size_location[0] = int(self.SCR_SIZE[0] / 15)
        dim_location = pos_location + size_location
        color_location = WHITE
        if self.location == 1:
            color_location = GREEN
        self.home_away_btn[0] = button(screen, 'D', dim_location, color_location, border = 1)
        pos_location[0] += size_location[0]
        dim_location = pos_location + size_location
        color_location = WHITE
        if self.location == 2:
            color_location = GREEN
        self.home_away_btn[1] = button(screen, 'E', dim_location, color_location, border = 1)


        if self.name != None:
            if team[self.name][1] == 'friendly':
                pos_opponent = [int(self.SCR_SIZE[0] / 15), int(self.SCR_SIZE[1] * 7 / 10)]
                size_opponent = [int(self.SCR_SIZE[0] * 4 / 15)-int(self.SCR_SIZE[1] / 10) , int(self.SCR_SIZE[1] / 10)]
                size_num_opponent = [int(self.SCR_SIZE[1] / 10), int(self.SCR_SIZE[1] / 10)]
                dim_opponent = pos_opponent + size_opponent
                self.opponent_btn = []
                self.num_opponent_btn = []

                if self.opponent[0] == None:
                    self.opponent_btn.append(button(screen, 'Adversaire', dim_opponent, border = 1))
                else:
                    self.opponent_btn.append(button(screen, self.opponent[0], dim_opponent, border = 1))

                dim_opponent[0] += size_opponent[0]
                if self.writting_num_opponent_id == 0:
                    color_num = BLUE
                else:
                    color_num = WHITE
                self.num_opponent_btn.append(
                    button(screen,self.num_opponent[0],
                            dim_opponent[0:2]+size_num_opponent, color_num,
                            border = 1))

                dim_opponent[0] += size_num_opponent[0]

                if self.opponent[1] == None:
                    self.opponent_btn.append(button(screen, 'Adversaire', dim_opponent, border = 1))
                else:
                    self.opponent_btn.append(button(screen, self.opponent[1], dim_opponent, border = 1))

                if self.writting_num_opponent_id == 1:
                    color_num = BLUE
                else:
                    color_num = WHITE
                dim_opponent[0] += size_opponent[0]
                self.num_opponent_btn.append(
                    button(screen,self.num_opponent[1],
                            dim_opponent[0:2]+size_num_opponent, color_num,
                            border = 1))

                dim_opponent[0] += size_num_opponent[0]

                if self.opponent[2] == None:
                    self.opponent_btn.append(button(screen, 'Adversaire', dim_opponent, border = 1))
                else:
                    self.opponent_btn.append(button(screen, self.opponent[2], dim_opponent, border = 1))

                if self.writting_num_opponent_id == 2:
                    color_num = BLUE
                else:
                    color_num = WHITE
                dim_opponent[0] += size_opponent[0]
                self.num_opponent_btn.append(
                    button(screen,self.num_opponent[2],
                            dim_opponent[0:2]+size_num_opponent, color_num,
                            border = 1))


            else:
                pos_opponent = [int(self.SCR_SIZE[0] / 15), int(self.SCR_SIZE[1] * 7 / 10)]
                size_opponent = [int(self.SCR_SIZE[0] * 13 / 15) -  int(self.SCR_SIZE[1] / 10),
                                 int(self.SCR_SIZE[1] / 10)]
                pos_num_opponent = [pos_opponent[0] + size_opponent[0], pos_opponent[1]]
                size_num_opponent = [size_opponent[1], size_opponent[1]]
                dim_opponent = pos_opponent + size_opponent
                dim_num_opponent = pos_num_opponent+ size_num_opponent
                if self.opponent == None:
                    text ='Adversaire'
                else:
                    text = self.opponent
                self.opponent_btn = button(screen, text, dim_opponent, border = 1)
                if self.writting_num_opponent:
                    color = BLUE
                else:
                    color = WHITE
                self.num_opponent_btn = button(screen, self.num_opponent,dim_num_opponent, color, border = 1)

        else:
            pos_opponent = [int(self.SCR_SIZE[0] / 15), int(self.SCR_SIZE[1] * 7 / 10)]
            size_opponent = [int(self.SCR_SIZE[0] * 13 / 15) -  int(self.SCR_SIZE[1] / 10),
                             int(self.SCR_SIZE[1] / 10)]
            pos_num_opponent = [pos_opponent[0] + size_opponent[0], pos_opponent[1]]
            size_num_opponent = [size_opponent[1], size_opponent[1]]
            dim_opponent = pos_opponent + size_opponent
            dim_num_opponent = pos_num_opponent+ size_num_opponent
            if self.opponent == None:
                text ='Adversaire'
            else:
                text = self.opponent
            self.opponent_btn = button(screen, text, dim_opponent, border = 1)
            self.num_opponent_btn = button(screen, self.num_opponent,dim_num_opponent, border = 1)

        dim_score = [0, self.home.SCR_SIZE[1] - 64,
                    128, 64]
        if self.writting_score:
            color = BLUE
        else:
            color = WHITE
        self.btn_score = button(screen, self.score, dim_score, color, border = 1)

        if self.choosing_team:
            self.choose_team(screen)


    def choose_team(self, screen):

        list_team = list(team.keys())
        pos = [self.team_btn[0][0], self.team_btn[0][1],
                self.team_btn[1][0], self.team_btn[1][1]]
        pos[1] += pos[3]
        pos[3] = pos[3]//2
        self.btn_more = button(screen, '+', pos, GREY2, border = 1)
        pos[1] += pos[3]
        pos[3] = self.SCR_SIZE[1] // 12
        self.choose_team_btn = []
        for i in range(6):
            t = list_team[i + self.team_part]
            self.choose_team_btn.append([button(screen, t, pos, border = 1), t])
            pos[1] += pos[3]

        pos[3] = pos[3]//2
        self.btn_less = button(screen, '-', pos, GREY2, border = 1)

    def search_opponent(self, screen):
        self.draw_opponent(screen)

        if not self.adding_opponent:
            if click_in(self.home.inputs['click_gauche'], self.validate_btn):
                self.choosing_opponent = False

            if self.name!=None :
                if team[self.name][1]=='friendly':
                    for i in range(len(self.pos_opponent)):
                        if click_in(self.home.inputs['click_gauche'], self.pos_opponent[i][0]):
                            self.opponent[self.choosing_opponent_id] = self.pos_opponent[i][1]
                else:
                    for i in range(len(self.pos_opponent)):
                        if click_in(self.home.inputs['click_gauche'], self.pos_opponent[i][0]):
                            self.opponent = self.pos_opponent[i][1]
            else:
                for i in range(len(self.pos_opponent)):
                    if click_in(self.home.inputs['click_gauche'], self.pos_opponent[i][0]):
                        self.opponent = self.pos_opponent[i][1]
            if len(list(opponent.keys())) > 24:
                if click_in(self.home.inputs['click_gauche'], self.button_less_more[0]) and self.opponent_part>0:
                    self.opponent_part -= 1

                elif click_in(self.home.inputs['click_gauche'], self.button_less_more[1]):
                    print('oioik')
                    if  self.opponent_part< (len(list(opponent.keys())) - 24) //4 + 1:
                        print('ok')

                        self.opponent_part += 1
            if click_in(self.home.inputs['click_gauche'], self.add_opponent_btn):
                self.adding_opponent = True
                self.opponent = ''

        else:
            self.add_opponent(screen)

    def draw_opponent(self, screen):
        screen.fill(WHITE)

        pos_input = [int(self.SCR_SIZE[0] /10), int(self.SCR_SIZE[1] / 10)]
        size_input = [int(self.SCR_SIZE[0] * 8 / 10), int(self.SCR_SIZE[1] / 10) ]
        dim_input = pos_input + size_input
        color = WHITE
        if self.adding_opponent:
            color = BLUE
        if team[self.name][1] == 'friendly':
            if self.opponent[self.choosing_opponent_id] == None:
                text ='Adversaire'
            else:
                text = self.opponent[self.choosing_opponent_id]
        else:
            if self.opponent == None:
                text ='Adversaire'
            else:
                text = self.opponent
        button(screen, text, dim_input, color, border= 1 )


        lst_opponent = list(opponent.keys())
        pos_opponent = [self.SCR_SIZE[0] / 10, pos_input[1] + size_input[1]]
        size_opponent = [self.SCR_SIZE[0]/ 5, self.SCR_SIZE[1]/10]
        dim_opponent = pos_opponent + size_opponent
        self.pos_opponent = []
        nbr_opponent_displayed = len(lst_opponent)

        if nbr_opponent_displayed > 24:
            if self.opponent_part*4+24 > nbr_opponent_displayed:
                nbr_opponent_displayed = 20 + nbr_opponent_displayed % 4
            else:
                nbr_opponent_displayed = 24
            dim = pos_opponent + [size_opponent[0]*4, size_opponent[1]/2]
            self.button_less_more = [
                button(screen, '+', dim, GREY)
            ]
            dim[1] += dim[3] + 6* dim_opponent[3]
            self.button_less_more.append(button(screen, '-', dim, GREY))
            dim_opponent[1]+= dim[3]

        for i in range(nbr_opponent_displayed):
            self.pos_opponent.append([button(screen,
                                            lst_opponent[i + self.opponent_part*4],
                                            dim_opponent,
                                            border = 1),
                                            lst_opponent[i + self.opponent_part*4]])
            if (i+1) % 4 == 0:
                dim_opponent[0] -= 3 *dim_opponent[2]
                dim_opponent[1] += dim_opponent[3]
            else:
                dim_opponent[0] += dim_opponent[2]

        size_validate = [int(self.SCR_SIZE[0] * 3 / 15), int(self.SCR_SIZE[1] / 10)]
        pos_validate = [ int(self.SCR_SIZE[0] / 2 - size_validate[0]/2),
                         int(self.SCR_SIZE[1]- size_validate[1])]
        dim_validate = pos_validate + size_validate
        self.validate_btn = button(screen, 'Valider', dim_validate, border = 1)

        dim = [0, self.SCR_SIZE[1] - 64, 64, 64]
        self.add_opponent_btn = button(screen, '+', dim, border = 1)

    def add_opponent(self, screen):
        if self.home.inputs['touche_presse'] != "" and self.home.inputs['touche_presse'].isalnum():
            self.opponent += self.home.inputs['touche_presse']
        if self.home.inputs['space']:
            self.opponent += " "
        if self.home.inputs["enter"] or self.home.inputs['click_gauche']:
            self.adding_opponent = False
            opponent[self.opponent] = []
        if self.home.inputs["backspace"] and len(self.opponent) >= 1:
            self.opponent = self.opponent[:-1]




