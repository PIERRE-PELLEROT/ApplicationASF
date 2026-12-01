# Créé par PIERRE.PELLEROT, le 22/10/2023 en Python 3.7
from PIL import Image, ImageDraw, ImageFont
from methode import *
import datetime

def export_img(event ,title):
    #print(title)
    if title == 'U11' or title == 'U13' or title == 'U15':
        image = Image.open('files/O-C.png')
    else:
        image = Image.open('files/essai.png')
    size = image.size
    background_color = image.getpixel((0,0))


    font = ImageFont.truetype('BAUHS93.TTF', 148)
    draw = ImageDraw.Draw(image)

    size_title = font.getsize(title)
    pos = [size[0]//2 - size_title[0]//2, 180 - size_title[1]//2]
    draw.text(pos, title, BLACK, font = font, align = 'center')

    team_font = 'BAUHS93.TTF'

    font = ImageFont.truetype(team_font, 60)
    def draw_rectangle(size, event={}):
        font = ImageFont.truetype(team_font, 60)
        rect = Image.new('RGBA', size)
        draw = ImageDraw.Draw(rect)
        draw.rectangle([(0,0), size], background_color, background_color, 3)

        match_color = BLACK

        head_color = GREY2
        head_txt_color = BLACK
        head_dim = [size[0]//5*2, 0, size[0]//5, size[1]//4]
        bottom_color = GREY2
        bottom_txt_color = BLACK
        border = BLACK
        bottom_dim = [size[0]//4, size[1]//4*3, size[0]//2, size[1]//4]
        # CAUTION: the 2nd tuple isn't the size but the 2nd point of the rectangle
        for i in range(head_dim[3]):
            draw.line([(head_dim[0] - i,i), (head_dim[0],i)], head_color, 1)
            draw.line([(head_dim[0] - i,i), (head_dim[0] - i,i)], border, 1)
            draw.line([ (head_dim[0] + head_dim[2],i),
                        (head_dim[0] + head_dim[2] + i,i)],
                         head_color, 1)
            draw.line([ (head_dim[0] + head_dim[2] + i,i),
                        (head_dim[0] + head_dim[2] + i,i)],
                         border, 1)
        draw.rectangle(((head_dim[0],head_dim[1]),
                        (head_dim[0] + head_dim[2], head_dim[1] + head_dim[3])),
                        head_color,
                        RED, -1)
        draw.line([(head_dim[0],head_dim[1]),(head_dim[0]+head_dim[2], head_dim[1])],border, 1 )

        for i in range(bottom_dim[3]):
            draw.line([ (bottom_dim[0] - (bottom_dim[3]-i),bottom_dim[1]+i),
                        (bottom_dim[0], bottom_dim[1]+i)]
                        , bottom_color, 1)
            draw.line([ (bottom_dim[0] - (bottom_dim[3]-i),bottom_dim[1]+i),
                        (bottom_dim[0] - (bottom_dim[3]-i),bottom_dim[1]+i)]
                        , border, 1)
            draw.line([ (bottom_dim[0]+ bottom_dim[2] , bottom_dim[1]+i),
                        (bottom_dim[0]+ bottom_dim[2] + (bottom_dim[3]-i),bottom_dim[1]+i)]
                        , bottom_color, 1)
            draw.line([ (bottom_dim[0]+ bottom_dim[2] + (bottom_dim[3]-i),bottom_dim[1]+i),
                        (bottom_dim[0]+ bottom_dim[2] + (bottom_dim[3]-i),bottom_dim[1]+i)]
                        , border, 1)
        draw.rectangle(((bottom_dim[0],bottom_dim[1]),
                        (bottom_dim[0] + bottom_dim[2], bottom_dim[1]+bottom_dim[3])),
                        bottom_color, RED, -1)
        draw.line([ (bottom_dim[0],bottom_dim[1]+bottom_dim[3]-1),
                    (bottom_dim[0]+bottom_dim[2],bottom_dim[1]+bottom_dim[3]-1)],
                    border, 1)

        draw.rectangle(((0,size[1]//4), (size[0], size[1]//4*3)), WHITE, BLACK, 3)

        if event['visitors']!='':
            txt =event['score']
        else:
            txt='REPOS'
        font = ImageFont.truetype(team_font, 80)
        size_line = font.getsize(txt)
        pos_line = [size[0]//2 - size_line[0]//2, size[1]//2 - size_line[1]//2,
                    #size[0]//2 + size_line[0]//2, size[1]//2
                    ]
        draw.text(pos_line, txt, match_color, font=font, align = 'center')

        size_txt = 60
        font = ImageFont.truetype(team_font, size_txt)
        txt = event['visitors']
        line_1 = cut_line(txt)
        height_txt = font.getsize(line_1)
        #print(height_txt)
        if line_1 != txt:
            while height_txt[0] >= size[0]//2-50 or height_txt[1] * 2 >= size[1]//2:
                size_txt -= 1
                font = ImageFont.truetype(team_font, size_txt)
                height_txt = font.getsize(line_1)
            pos = [size[0]//4 * 3 - height_txt[0]//2, size[1]//2 - height_txt[1]*2//2]
        else:
            x = search_caractere(line_1, '/')
            #print(x, title, line_1)
            if x:
                line_1[:x] +='\n' + line_1[x:]
                line_1 = cut_line(line_1)
                while height_txt[0] >= size[0]//2-50 or height_txt[1] * 2 >= size[1]//2:
                    size_txt -= 1
                    font = ImageFont.truetype(team_font, size_txt)
                    height_txt = font.getsize(line_1)
                pos = [size[0]//4 * 3 - height_txt[0]//2, size[1]//2 - height_txt[1]*2//2]

            else:
                while height_txt[0] >= size[0]//2-50 :
                    #print(height_txt[0], size[0]//2)
                    size_txt -= 1
                    font = ImageFont.truetype('arial.ttf', size_txt)
                    height_txt = font.getsize(line_1)

                pos = [size[0]//4 * 3 - height_txt[0]//2, size[1]//2 - 56//2]
        draw.text(pos, txt, match_color, font = font, align = 'center')

        size_txt = 60
        font = ImageFont.truetype(team_font, size_txt)
        txt = event['local']
        line_1 = cut_line(txt)
        height_txt = font.getsize(line_1)
        if line_1 != txt:
            #print('ok')
            while height_txt[0] >= size[0]//2-50 or height_txt[1] * 2 >= size[1]//2:
                #print(height_txt, size)
                size_txt -= 1
                font = ImageFont.truetype(team_font, size_txt)
                height_txt = font.getsize(line_1)
            print(size[0]//4, height_txt[0]//2)
            pos = [size[0]//4 - height_txt[0]//2, size[1]//2 - height_txt[1]*2//2]
            print(pos)
        else:
            if height_txt[0] >= size[0]//2-75 :
                x = search_caractere(line_1, '/')
                #print(x, title, line_1)
                if x:
                    txt = line_1[:x] +'\n' + line_1[x+2:]
                    line_2 = line_1[x+2:]
                    line_1 = cut_line(txt)
                    if font.getsize(line_1)[0] > font.getsize(line_2)[0]:
                        height_txt = font.getsize(line_1)
                    else:
                        height_txt = font.getsize(line_2)
                    #print(height_txt, size[0])
                    while height_txt[0] >= size[0]//2-75 or height_txt[1] * 2 >= size[1]//2:
                        #print(height_txt, size)
                        size_txt -= 1
                        font = ImageFont.truetype(team_font, size_txt)
                        height_txt = font.getsize(line_1)
                    pos = [size[0]//4 - 25 - height_txt[0]//2, size[1]//2 - height_txt[1]*2//2]
                    #print(pos)
                else:
                    while height_txt[0] >= size[0]//2-50 :
                        #print(height_txt[0], size[0]//2)
                        size_txt -= 1
                        font = ImageFont.truetype(team_font, size_txt)
                        height_txt = font.getsize(line_1)

                    pos = [size[0]//4 - 25 - height_txt[0]//2, size[1]//2 - 56//2]
            else:
                    pos = [size[0]//4 - 25 - height_txt[0]//2, size[1]//2 - 56//2]
        print(pos, title, txt)
        draw.text(pos, txt, match_color, font = font, align = 'center')


        font = ImageFont.truetype('arial.ttf', 50)
        txt_championship = event['championship']
        size_txt = font.getsize(txt_championship)
        pos = [size[0]//2 - size_txt[0]//2, size[1]//8 - size_txt[1]//2]
        draw.text(pos, txt_championship, head_txt_color, font = font, align = 'center')

        txt_date = event['date']
        size_txt = font.getsize(txt_date)
        pos = [size[0]//2 - size_txt[0]//2, size[1]//8 * 7 - size_txt[1]//2]
        draw.text(pos, txt_date, bottom_txt_color, font = font, align = 'center')



        return rect

    size_rect = (1500,300)
    #image.paste(location_img[0], (0,0))
    if len(event) == 1:
        image.paste(draw_rectangle(size_rect, event[0]), (size[0]//2 - size_rect[0]//2,1000))
    elif len(event) == 2:
        image.paste(draw_rectangle(size_rect, event[0]), (size[0]//2 - size_rect[0]//2,750))
        image.paste(draw_rectangle(size_rect, event[1]), (size[0]//2 - size_rect[0]//2,1250))
    else:
        image.paste(draw_rectangle(size_rect, event[0]), (size[0]//2 - size_rect[0]//2,500))
        image.paste(draw_rectangle(size_rect, event[1]), (size[0]//2 - size_rect[0]//2,1000))
        image.paste(draw_rectangle(size_rect, event[2]), (size[0]//2 - size_rect[0]//2,1500))

    #image.show()
    file_name = str(datetime.date.today()) + '_' + title +'.png'
    image.save('Results/'+file_name, 'PNG')

event = {

    'local': "here",
    'visitors':'away',
    'date':'12/10 - 12:00',
    'championship':'U12 DEP',
    'location': 1,
    'score':'-'
    }
#x = draw_rectangle((1500,300), event).show
#export_img([event, event, event])


font = ImageFont.truetype('BAUHS93.TTF', 10)

