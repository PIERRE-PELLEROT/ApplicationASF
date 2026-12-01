# Créé par PIERRE.PELLEROT, le 09/11/2023 en Python 3.7
from PIL import Image


image = Image.open('photofoot2.png')
fond = (0,0,0,0)#(244,67,54, 255)

for i in range(image.size[0]):

    for j in range(image.size[1]):
        if image.getpixel((i,j)) != fond :
            x=image.getpixel((i,j))
            image.putpixel((i,j),(174,0,4))#(x[0]//12,x[1]//10,x[2]//10))
image.show()