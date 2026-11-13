import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import os
from src.utils.image_loader import loader_image

from src.utils.style import BG_PRIMARY , BG_SECONDARY , FONT_BOLD , FONT

class CatalogWindow:
    def __init__(self,root: tk.Tk):
        self.root = root
        self.root.title('Чудо обувь - каталог')
        self.root.geometry('1200x900')
        self.root.iconbitmap('resources/Чудо Обувь.ico')
        self.root.configure(bg=BG_PRIMARY)

        self.header_build()

    def header_build(self):
        header = tk.Frame(master=self.root, bg=BG_SECONDARY , height=80)
        header.pack(fill='x',side='top')

        self.logo = loader_image('resources/Чудо Обувь.png',(50,50))
        tk.Label(master=header , image=self.logo , bg=BG_SECONDARY).pack(side='left',padx=10 , fill='y')

        filters_frame = tk.Frame(master=header , bg=BG_SECONDARY)
        filters_frame.pack(side='left',fill='both' , padx=10 , expand=True)

        user_fio = 'Иванов И.И.'
        user_role = 'Администратор'
        user_frame = tk.Frame(master=header , bg=BG_SECONDARY)
        user_frame.pack(side='right', fill='y')
        tk.Label(master=user_frame , bg=BG_SECONDARY , font=FONT_BOLD , text=user_fio).pack(side='top',pady=5)
        tk.Label(master=user_frame , bg=BG_SECONDARY , font=FONT , text=user_role).pack(side='bottom',pady=5)


    def catalog_bulid(self):
        """Создание прокруки каталога карточек"""
        container = tk.Frame(master=self.root,bg=BG_PRIMARY)
        container.pack(side='top',fill='both',expand=True)

        canvas = tk.Canvas(master=container, bg=BG_PRIMARY)
        scrollbar = tk.Scrollbar(master=container, orient='vertical' , command=canvas.yview)

        self.card_frame = tk.Frame(master=canvas , bg=BG_PRIMARY)
        self.card_frame.bind(sequence='<Configure>',func=lambda e:canvas.configure(scrollregion=canvas.bbox('all')))

        canvas.create_window((0,0),anchor='nw',window=self.card_frame)
        canvas.configure(yscrollcommand=scrollbar.set)

        def scrolll_mouse(event):
            if event.delta > 0:
                canvas.yview_scroll(-1 , 'units')
            else:
                canvas.yview_scroll(1 , 'units')
        canvas.pack(side='left',fill='both',expand=True)
        scrollbar.pack(side='right',fill='y')
        canvas.bind_all(sequence='<MouseWheel>',func=scrolll_mouse)

        #cards = get_catalogs()
        #for card in card:
        #    self.create_card(card)

    def create_card(self , product):
        card_bg = product.highlight if product.highlight  else BG_PRIMARY
        card = tk.Frame(
            master=self.card_frame,
            bg=card_bg,
            relief='solid',
            borderwidth=1
        )
        card.pack(fill='x', padx=15,pady=5)

        img_photo = loader_image(f'resources\Images\{product.image_path}', (120,120))
        img_lable = tk.Label(master=card,image=img_photo ,bg=card_bg)
        img_lable.image = img_photo
        img_lable.pack(side='left',padx=10 , pady=10)

        info = tk.Frame(bg=self.card_frame , master=card)
        info.pack(side='left' , fill='both' , expand=True, padx=10 , pady=10)

        tk.Label(
            master=info,
            bg=card_bg,
            anchor='s',
            font=FONT_BOLD,
            text=f'{product.manufacturer} | {product.product_name}'
        ).pack(fill='x', pady=(0 , 8))

        tk.Label(
            master=info,
            bg=card_bg,
            anchor='w',
            font=FONT,
            text=f"Категория: {product.category}"
        ).pack(fill='x')

        tk.Label(
            master=info,
            text=f"Количество: {product.total_qantity}",
            bg=card_bg,
            anchor='w',
            font=FONT
        ).pack(fill='x')

        tk.Label(master=info,
                text=f'Состав: {product.composition}',
                bg=card_bg,
                font=FONT,
                anchor='w',
                wraplength=500
            ).pack(fill='x', pady=(0 , 5))

        tk.Label(master=card,
                bg=card_bg,
                font=FONT_BOLD).pack(side='right')