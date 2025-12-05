#Kisel artyom
from PIL import Image, ImageFilter, ImageDraw, ImageFont

class ImageHandler():
    imgName = None
    img = None
    def __init__(self):
        self.path = input("Введите путь к картинке: ")
        
    def loadImg(self):
        self.img = Image.open(self.path)
        self.img.load()
        self.imgName = self.img.filename

    def SaveAsImg(self):
        as_save_path = input ("Введите имя картинки: ")
        self.img.save(f"Переделанные картинки\\{as_save_path}")
        self.savePath = as_save_path

    def resizeImg(self,w,h):
        self.img = self.img.resize((w,h))
    def thumbNail(self):
        self.img = self.img.resize((200,200))



class ImageProcessor():
    img = None

    def loadImg(self,hand):
        self.img = hand.img

    def countourImg(self):
        self.img = self.img.filter(ImageFilter.CONTOUR)

    def unloadImg(self,hand):
        hand.img = self.img

    def textImg(self,str):
        Img_editable = ImageDraw.Draw(self.img)  
        myfont =ImageFont.truetype("fonts\\timesnrcyrmt_bold.ttf", 30)
        Img_editable.text(
    (50,100),
    str,
    fill='#1C0606',
    font=myfont,
    encoding='UTF-8'
    )