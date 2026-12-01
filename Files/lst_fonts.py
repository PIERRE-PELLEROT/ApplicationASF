# Créé par PIERRE.PELLEROT, le 19/11/2023 en Python 3.7
from glob import iglob
from PIL import ImageFont
ttf = ImageFont.truetype(font="c:/Windows/Fonts/cour.ttf")  # returns new FreeTypeFont object
ttf.getname()  # returns `family' and `type'.
('Courier New', 'Regular')
for fn in iglob("c:/Windows/Fonts/*.*"):
    try:
        ttf = ImageFont.truetype(font=fn)
        print("FT {}: {}".format(fn, ttf.getname()))
    except Exception as e:
        print("XX {}: {}".format(fn, e))
