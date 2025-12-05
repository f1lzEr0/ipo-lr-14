#Kisel artyom
from PIL import Image
import ImageClasses as IS
        
hand = IS.ImageHandler()
proc_hand = IS.ImageProcessor()
hand.loadImg()
hand.thumbNail()
proc_hand.loadImg(hand)
proc_hand.countourImg()
proc_hand.textImg("Вариант 3")
proc_hand.unloadImg(hand)
hand.SaveAsImg()