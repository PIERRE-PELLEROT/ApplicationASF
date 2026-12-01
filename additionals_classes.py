# Créé par PIERRE.PELLEROT, le 21/12/2023 en Python 3.7
from methode import button, rect, YELLOW, RED, click_in, WHITE, BLUE
import methode
from random import randint
class Team:
    def __init__(self, name):
        self.name = name
        self.match_played = 0
        self.points = 0
        self.goal_for = 0
        self.goal_against = 0
        self.goal_diff = 0


    def __repr__(self):
        return self.name

    def get_calendar(self,calendar):
        self.calendar= []
        for i in range(len(calendar)):
            if calendar[i].team1 == self or calendar[i].team2 == self:
                self.calendar.append(calendar[i])


class Hour:
    def __init__(self, hour:int, minute:int):
        self.hour = hour
        self.minute = minute

    def __repr__(self):
        if self.hour < 10 and self.minute<10:
            return "0" + str(self.hour) + ":" + "0" + str(self.minute)
        elif self.minute<10:
            return str(self.hour) + ":" + "0" + str(self.minute)
        elif self.hour<10:
            return "0" + str(self.hour) + ":" + str(self.minute)
        return str(self.hour) + ":" + str(self.minute)

    def add_minutes(self, minutes, create_new_hour = False):
        if not create_new_hour:
            while minutes >= 60:
                self.hour+=1
                minutes -= 60
            self.minute += minutes
            if self.minute >= 60:
                self.minute -= 60
                self.hour += 1
            if self.hour >= 24:
                self.hour -= 24

        else:
            new_hour = Hour(self.hour, self.minute)
            new_hour.add_minutes(minutes)
            return new_hour


class Groups:
    def __init__(self, name, teams):
        self.teams = teams
        self.name = name

        for i in range(len(self.teams)):
            self.teams[i].group = str(self)

        self.ranking = self.teams.copy()
    def __repr__(self):
        return 'Groupe '+self.name
    def update_ranking(self):
        def sort_by_goal_for(team):
            return team.goal_for
        def sort_by_goal_diff(team):
            return team.goal_diff
        def sort_by_points(team):
            return team.points

        self.ranking = sorted(self.ranking, key= sort_by_goal_for, reverse = True)
        self.ranking = sorted(self.ranking, key= sort_by_goal_diff, reverse = True)
        self.ranking = sorted(self.ranking, key= sort_by_points, reverse = True)

    def draw_ranking(self, screen, pos, size):
        size[0] = size[0]//6 * 6
        height = size[1]//(len(self.teams)+2)
        button(screen, self, (pos[0], pos[1], size[0], height), border = 1)
        pos[1]+=height
        button(screen,'Equipe', (pos[0], pos[1],size[0]//2,height),border = 1)
        button( screen,'Pts',
                (pos[0]+size[0]//2, pos[1],size[0]//6,height),
                border = 1)
        button( screen,'DB',
                (pos[0]+size[0]//2+size[0]//6, pos[1],size[0]//6,height),
                border = 1)
        button( screen,'BP',
                (pos[0]+size[0]//2+size[0]//3, pos[1],size[0]//6,height),
                border = 1)
        pos[1]+=height
        for i in range(len(self.teams)):
            button(screen,self.ranking[i], (pos[0], pos[1]+height*i,size[0]//2,height),border = 1)
            button( screen,self.ranking[i].points,
                    (pos[0]+size[0]//2, pos[1]+height*i,size[0]//6,height),
                    border = 1)
            button( screen,self.ranking[i].goal_diff,
                    (pos[0]+size[0]//2+size[0]//6, pos[1]+height*i,size[0]//6,height),
                    border = 1)
            button( screen,self.ranking[i].goal_for,
                    (pos[0]+size[0]//2+size[0]//3, pos[1]+height*i,size[0]//6,height),
                    border = 1)

    def draw_games(self, screen, pos, size):
        button(screen, 'Hola',pos+size, border=1)

    def create_calendar(self, first_game:Hour, time_game, time_btw_game, rotation):
        """rotation = numbers of groups"""
        if len(self.teams) == 4:
            second_game = first_game.add_minutes((time_game+time_btw_game)*rotation, True)
            third_game = second_game.add_minutes((time_game+time_btw_game)*rotation, True)
            self.calendar=[
        Match([ self.teams[0] , self.teams[1] ], first_game , 'A', str(self)),
        Match([ self.teams[2] , self.teams[3] ], first_game , 'B', str(self)),
        Match([ self.teams[0] , self.teams[2] ], second_game , 'A', str(self)),
        Match([ self.teams[1] , self.teams[3] ], second_game , 'B', str(self)),
        Match([ self.teams[0] , self.teams[3] ], third_game , 'A', str(self)),
        Match([ self.teams[2] , self.teams[1] ], third_game , 'B', str(self)),
                             ]
        elif len(self.teams) == 6:
            self.calendar=[
        [ self.teams[0] , self.teams[1] ] , [self.teams[2],self.teams[3] ] , [ self.teams[0] , self.teams[1] ] ,
        [ self.teams[0] , self.teams[2] ] , [self.teams[1],self.teams[3] ] ,
        [ self.teams[0] , self.teams[3] ] , [self.teams[2],self.teams[1] ] ,
        [ self.teams[0] , self.teams[4] ] , [self.teams[2],self.teams[1] ] ,
        [ self.teams[0] , self.teams[5] ] , [self.teams[2],self.teams[1] ] ,
                             ]


class Tournament:

    def __init__(self, name:str, groups:list):
        self.groups = groups
        self.name = name
        self.fields = [Field('A'), Field('B')]

    def __repr__(self):
        return self.name

    def create_calendar(self, first_game:Hour, time_game:int, time_btw_game:int):

        num_groups = len(self.groups)
        second_game = first_game.add_minutes(time_btw_game+time_game, True)
        third_game = second_game.add_minutes(time_btw_game+time_game, True)
        fourth_game = third_game.add_minutes(time_btw_game+time_game, True)
        self.groups[0].create_calendar(first_game, time_game, time_btw_game, num_groups )
        self.groups[1].create_calendar(second_game, time_game, time_btw_game, num_groups)
        self.groups[2].create_calendar(third_game, time_game, time_btw_game, num_groups)
        self.groups[3].create_calendar(fourth_game, time_game, time_btw_game, num_groups)

        self.calendar = self.groups[0].calendar + self.groups[1].calendar
        self.calendar += self.groups[2].calendar + self.groups[3].calendar

        self.calendar.sort(key = sort_calendar_by_minute)
        self.calendar.sort(key = sort_calendar_by_hour)

        for i in range(len(self.groups)):
            for j in range(len(self.groups[i].teams)):
                self.groups[i].teams[j].get_calendar(self.calendar)

        for i in range(len(self.fields)):
            self.fields[i].get_calendar(self.calendar)

class Match:
    def __init__(self, teams, hour:Hour, field:str, group:str, type:str = 'groups' ):
        self.team1= teams[0]
        self.team2 = teams[1]
        self.hour = hour
        self.field = field
        self.group = group
        self.score = None
        self.type = type
    def __repr__(self):
        match = str(self.team1) + " VS " + str(self.team2)
        return  match + " " + str(self.hour) + " " + self.field + " || " + self.group
        return  str(self.hour) + " || " + self.group

class Field:
    def __init__(self, name):
        self.name= name

    def get_calendar(self, calendar):
        self.calendar = []
        for i in range(len(calendar)):
            if calendar[i].field == self.name:
                self.calendar.append(calendar[i])

    def _draw_calendar_(self, screen, pos, size):
        size[1] = (size[1]//(len(self.calendar)+1)) *(len(self.calendar)+1)
        rect(screen, pos, size, YELLOW, 1)
        height = size[1]//(len(self.calendar)+1)
        dim = [pos[0], pos[1], size[0], height]
        button(screen, 'TERRAIN '+self.name, dim, border = 1 )
        size_text = 35
        for i in range(len(self.calendar)):
            dim[1] += height
            hour = self.calendar[i].hour
            dim_hour = dim.copy()
            dim_hour[2] = int(size[0]/8)
            button(screen, hour, dim_hour, border = 1,size_text = size_text)
            dim_team_1 = dim.copy()
            dim_team_1[0] += dim_hour[2]
            dim_team_1[2] = int(size[0]/8*3)
            button(screen, self.calendar[i].team1, dim_team_1, border = 1, size_text = size_text)
            dim_score = dim_hour.copy()
            dim_score[0] += dim_hour[2] + dim_team_1[2]
            if  self.calendar[i].score == None:
                txt = '-'
            else:
                txt =  self.calendar[i].score
            button(screen, txt, dim_score, border = 1,size_text = size_text)
            dim_team_2 = dim_team_1.copy()
            dim_team_2[0] += dim_team_1[2] + dim_score[2]
            button(screen, self.calendar[i].team2, dim_team_2, border = 1,size_text = size_text)

    def __repr__(self):
        return "TERRAIN " + self.name

class Edit:
    def __init__(self, main, tournament_u11:Tournament, tournament_u9:Tournament):
        self.main = main
        self.u11_tournament = tournament_u11
        self.u9_tournament = tournament_u9
        self.current_tournament = self.u11_tournament
        self.current_field = self.u11_tournament.fields[0]
        self.writting_score = False
        self.writting_score_id = None
        self.part = 0

    def _step_(self, screen):
        self._draw_(screen)


        if self.writting_score:
            self.write_score()

        else:
            if click_in(self.main.inputs['click_gauche'], self.u11_btn):
                self.current_tournament = self.u11_tournament
            elif click_in(self.main.inputs['click_gauche'], self.u9_btn):
                self.current_tournament = self.u9_tournament
            for i in range(len(self.btn_fields)):

                if click_in(self.main.inputs['click_gauche'], self.btn_fields[i]):
                    self.current_field = self.current_tournament.fields[i]
            for i in range(len(self.btn_score)):
                if click_in(self.main.inputs['click_gauche'], self.btn_score[i]):
                    self.writting_score = True
                    self.writting_score_id = i
                    self.current_field.calendar[i+self.part].score = ""

            if click_in(self.main.inputs['click_gauche'], self.maj_ranking_button):
                for i in range(len(self.current_tournament.groups)):
                    self.current_tournament.groups[i].update_ranking()

            if click_in(self.main.inputs['click_gauche'], self.btn_more_less[0]):
                if self.part > 0:
                    self.part -= 1
            if click_in(self.main.inputs['click_gauche'], self.btn_more_less[1]):
                if self.part < len(self.current_field.calendar) -8:
                    self.part += 1

    def _draw_(self, screen):
        screen.fill(RED)
        self.u9_btn = button(screen, 'U9', [0,0,64,64], border = 1)
        self.u11_btn = button(screen, 'U11', [0,64,64,64], border = 1)

        size = [self.main.SCR_SIZE[0]//10*8, 128]
        dim = [self.main.SCR_SIZE[0]//10,
            0, size[0]//len(self.current_tournament.fields), 128]

        self.btn_fields = []
        for i in range(len(self.current_tournament.fields)):

            field = self.current_tournament.fields[i]
            self.btn_fields.append(button(screen, field, dim, border = 1))
            dim[0]+=dim[2]

        nbr_of_games = len(self.current_field.calendar)
        if nbr_of_games > 8:
            nbr_of_games = 8

        dim_btn = [self.main.SCR_SIZE[0]//10, 160, self.main.SCR_SIZE[0]//10*8, 32]

        self.btn_more_less= [button(screen, "+",dim_btn, border =1)]
        dim_btn[1]+=dim_btn[3]
        dim = [self.main.SCR_SIZE[0]//10, 192, self.main.SCR_SIZE[0]//10, 64]
        self.btn_score = []
        for i in range(nbr_of_games):
            id = i +self.part

            dim_hour = [0, dim[1], dim[0], dim[3]]
            button(screen, self.current_field.calendar[id].hour, dim_hour, border = 1)
            button(screen, self.current_field.calendar[id].group, dim, border=1)
            dim[0] += dim[2]
            dim[2] = self.main.SCR_SIZE[0]//10*3
            button(screen, self.current_field.calendar[id].team1, dim, border=1)
            dim[0]+=dim[2]
            dim[2] = self.main.SCR_SIZE[0]//10
            if self.current_field.calendar[id].score == None:
                score = "-"
            else:
                score = self.current_field.calendar[id].score
            color = WHITE
            if self.writting_score_id == i:
                color = BLUE
            self.btn_score.append(button(screen, score, dim, color, border=1))
            dim[0]+=dim[2]
            dim[2] = self.main.SCR_SIZE[0]//10*3
            button(screen, self.current_field.calendar[id].team2, dim, border=1)

            dim[0]-=dim[2]
            dim[2] = self.main.SCR_SIZE[0]//10
            dim[0]-=dim[2]
            dim[0]-=dim[2]

            dim[1]+=dim[3]
            dim_btn[1] += dim[3]

        dim = [0, self.main.SCR_SIZE[1] - 64, dim[2], 64]
        self.maj_ranking_button = button(screen, 'MAJ', dim, border = 1)
        self.btn_more_less.append(button(screen, '-', dim_btn, border = 1))


    def write_score(self):
        score = self.current_field.calendar[self.writting_score_id + self.part].score
        if self.main.inputs['enter']:
            try:
                self.save_score(self.writting_score_id + self.part)
                self.writting_score = False
                self.writting_score_id = None
            except: pass
        elif self.main.inputs['backspace'] and len(score)>0:
            self.current_field.calendar[self.writting_score_id + self.part].score = self.current_field.calendar[self.writting_score_id + self.part].score[:-1]
        elif self.main.inputs['touche_presse'].isnumeric() or self.main.inputs['touche_presse']=="-" :
            self.current_field.calendar[self.writting_score_id + self.part].score += self.main.inputs['touche_presse']

    def save_score(self, id):
        match = self.current_field.calendar[id]
        score = match.score
        if match.type == 'groups':
            x = methode.search_caractere(score, '-')
            score_team1 = int(score[:x])
            score_team2 = int(score[x+1:])

            match.team1.goal_for += score_team1
            match.team2.goal_for += score_team2

            match.team1.goal_against += score_team2
            match.team2.goal_against += score_team1

            match.team1.goal_diff += score_team1 - score_team2
            match.team2.goal_diff += score_team2 - score_team1

            match.team1.match_played += 1
            match.team2.match_played += 1

            if score_team1 > score_team2:
                match.team1.points += points_win
                match.team2.points += points_defeat
            elif score_team2 > score_team1:
                match.team1.points += points_defeat
                match.team2.points += points_win
            else:
                match.team1.points += points_draw
                match.team2.points += points_draw






def create_groups(team:list, num_by_group):

    groups = [None] * (len(team)//num_by_group)

    for i in range(len(groups)):
        groups[i] = []
        for j in range(num_by_group):
            a = team[randint(0,len(team)-1)]
            team.remove(a)
            groups[i].append(a)

    return groups

def sort_calendar_by_hour(match: Match):
    return match.hour.hour
def sort_calendar_by_minute(match: Match):
    return match.hour.minute

t = [Team('C'),
Team('D'),
Team('Oizé-Cérans 2'),
Team('US Guécélard 1'),
Team('Mayet 1'),
Team('Moncé'),
Team('Oizé-Cérans 1'),
Team('US Guécélard 2'),
Team('A'),
Team('B'),
Team('Oizé-Cérans 3'),
Team('Aune'),
Team('Mayet 2'),
Team('Moncé 2'),
Team('Aune 2'),
Team('La suze')]

points_win = 3
points_draw = 1
points_defeat = 0





#x = open('ess.csv')
