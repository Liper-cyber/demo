import tkinter as tk
from tkinter import ttk
from PIL import Image , ImageTk
import os
from tkinter import messagebox
from src.utils.image_loader import loader_image

from src.services.catalog_service import get_catalog
from src.services.permission_service import has_permission
from src.utils.style import LOWCOUNT , ACENT , FONT ,BG_PRIMARY , BG_SECONDARY , FONT_PRICE , FONT_BOLD , FONT_TITLE

class CatalogWindow:
    def __init__(self , root: tk.Tk , user=None):
        self.root = root
        self.user = user
        self.root.title('Чудо обувь - Каталог')
        self.root.geometry("1000x750")
        self.root.configure(bg=BG_PRIMARY)
        self.root.resizable(True , True)
        self.root.iconbitmap('resources/Чудо Обувь.ico')

        self.build_header()
        self.build_notebook()
    
    def build_header(self):
            """Шапка с логотипом и кнопками взаимодействия"""
            header = tk.Frame(self.root , bg=BG_SECONDARY , height=80)
            header.pack(fill='x' , side='top')
    
            # ЛЕвая часть
            self.img_logo = loader_image("resources/Чудо Обувь.png" , (50,50))
            tk.Label(master=header, image=self.img_logo , bg=BG_SECONDARY).pack(side='left' , padx=10 , fill='y')
    
            # Центральная панель с фильтрацияей
            control_panel = tk.Frame(master=header, bg=BG_SECONDARY)
            control_panel.pack(side='left',fill='both',padx=10 , expand=True)
    
            # Левая панель с ФИО и ролью вошедшего пользователя
            fio_user = self.user.full_name if self.user else 'Гость'
            fio_role_txt = self.user.role_name if (self.user and self.user.role_name) else '—'
            fio_frame = tk.Frame(master=header , bg=BG_SECONDARY)
            fio_frame.pack(side='right',fill='y',padx=10)
            fio_name_user = tk.Label(master=fio_frame , bg=BG_SECONDARY , text=fio_user , font=FONT_BOLD)
            fio_name_user.pack(side='top',pady=5)
            fio_role_user = tk.Label(master=fio_frame ,text=fio_role_txt ,font=FONT , bg=BG_SECONDARY)
            fio_role_user.pack(side='bottom')
    
    def build_notebook(self):
        """Вкладки приложения: каталог + ролевая тестовая вкладка."""
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill='both' , expand=True)

        tab_catalog = tk.Frame(self.notebook , bg=BG_PRIMARY)
        self.notebook.add(tab_catalog , text='Каталог')
        self._build_catalog(tab_catalog)

        # Дополнительная вкладка доступна только ролям с разрешением 'test'
        if has_permission(self.user.role_name if self.user else None , 'test'):
            tab_test = tk.Frame(self.notebook , bg=BG_PRIMARY)
            self.notebook.add(tab_test , text='Тест')
            self._build_test_tab(tab_test)

    def _build_test_tab(self , parent):
        """Содержимое тестовой вкладки (кнопка «Тест»)."""
        frame = tk.Frame(parent , bg=BG_PRIMARY)
        frame.place(relx=0.5 , rely=0.5 , anchor='center')

        tk.Label(frame , text="Тестовая функция" , font=FONT_TITLE , bg=BG_PRIMARY).pack(pady=(0 , 20))

        btn = tk.Button(
            frame , text="Тест" , font=FONT_BOLD ,
            bg=ACENT , fg="#FFFFFF" , activebackground=ACENT , activeforeground="#FFFFFF" ,
            relief='flat' , bd=0 , padx=30 , pady=8 , command=self._on_test
        )
        btn.pack()

    def _on_test(self):
        name = self.user.full_name if self.user else 'Гость'
        role = self.user.role_name if (self.user and self.user.role_name) else '—'
        messagebox.showinfo("Тест" , f"Выполнено!\n\nПользователь: {name}\nРоль: {role}")

    def _build_catalog(self , parent):
        """Скроллируеммый каталог карточек"""
        container = tk.Frame(parent , bg=BG_PRIMARY)
        container.pack(fill='both' , expand=True)
       
        canvas = tk.Canvas(master=container , bg=BG_PRIMARY)
        scrollbar = tk.Scrollbar(master=container , orient='vertical' ,command=canvas.yview)
        
        self.cards_frame = tk.Frame(master=canvas , bg=BG_PRIMARY)
        self.cards_frame.bind(sequence='<Configure>', func=lambda e:canvas.configure(scrollregion=canvas.bbox('all')))
        
        canvas.create_window((0,0) , window=self.cards_frame , anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        
        def scroll_mouse(event):
            if event.delta > 0:
                canvas.yview_scroll(-1,'units')
            else:
                canvas.yview_scroll(1,'units')

        canvas.pack(side='left',fill='both',expand=True)
        scrollbar.pack(side='right',fill='y')
        canvas.bind_all(sequence='<MouseWheel>',func=scroll_mouse)

        cards = get_catalog()
        for card in cards:
            self.render_card(card)
    
    def render_card(self, product):
        """Одна карточка товара (пункты 3, 5, 6)"""
        # Пункт 6: подсветка если количество <= 3
        card_bg = product.highlight if product.highlight else BG_SECONDARY
        
        card = tk.Frame(
            self.cards_frame,
            bg=card_bg,
            relief='solid',
            borderwidth=1,
            highlightbackground="#3C11B1"
        )
        card.pack(fill='x', padx=15, pady=8)
        
        # === Картинка (пункт 4: заглушка если нет) ===
        img_path = os.path.join('resources', 'images', product.image_path)
        photo = loader_image(img_path, size=(140, 140))
        
        img_label = tk.Label(card, image=photo, bg=card_bg)
        img_label.image = photo  # ВАЖНО: держим ссылку
        img_label.pack(side='left', padx=15, pady=15)
        
        # === Информация (пункт 3) ===
        info = tk.Frame(card, bg=card_bg)
        info.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        
        # Производство | Наименование (сверху, жирным)
        tk.Label(
            info,
            text=f"{product.manufacturer} | {product.product_name}",
            font=FONT_BOLD,
            bg=card_bg,
            anchor='s'
        ).pack(fill='x', pady=(0, 8))
        
        # Категория
        tk.Label(
            info,
            text=f"Категория: {product.category}",
            font=FONT,
            bg=card_bg,
            anchor='w'
        ).pack(fill='x')
        
        # Количество
        tk.Label(
            info,
            text=f"Количество: {product.total_qantity}",
            font=FONT,
            bg=card_bg,
            anchor='w'
        ).pack(fill='x')
        
        # Состав (многострочный, с переносом)
        tk.Label(
            info,
            text=f"Состав: {product.composition}",
            font=FONT,
            bg=card_bg,
            anchor='w',
            wraplength=550
        ).pack(fill='x', pady=(0, 5))
        
        # === Цена (справа, крупно) ===
        price_frame = tk.Frame(card, bg=card_bg)
        price_frame.pack(side='right', padx=20, pady=15)
        
        # Если цена со скидкой — показать старую зачёркнутой
        if product.final_price < product.price:
            tk.Label(
                price_frame,
                text=f"{product.price} ₽",
                font=('Calibri', 11, 'overstrike'),
                bg=card_bg,
                fg='#888888'
            ).pack(anchor='e')
        
        tk.Label(
            price_frame,
            text=f"{product.final_price:.0f} ₽",
            font=FONT_PRICE,
            bg=card_bg,
            fg='#000000'
        ).pack(anchor='e')