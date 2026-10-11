import os
from PIL import Image , ImageTk

def loader_image(path , size=(120,120)):
    """Загрузить картинку или вернуть заглушку"""
    if not os.path.exists(path):
        path = 'resources/picture.png'
    img = Image.open(path).resize(size)
    return ImageTk.PhotoImage(img)