import tkinter as tk
from tkinter import ttk
from PIL import Image , ImageTk
import os
from src.utils.image_loader import loader_image

from src.services.catalog_service import get_catalog
from src.utils.style import LOWCOUNT , ACENT , FONT ,BG_PRIMARY , BG_SECONDARY , FONT_PRICE , FONT_BOLD , FONT_TITLE

class CatalogWindow:
    def __init__(self , root: tk.Tk):
        self.root = root
        self.root.title('Чудо обувь - Каталог')
        self.root.geometry("1000x750")
        self.root.configure(bg=BG_PRIMARY)
        self.root.iconbitmap('resources/Чудо Обувь.ico')

        self.build_header()
        self.build_catalog()
    
    def build_header(self):
        """Шапка с логотипом и заголовком"""
        header = tk.Frame(self.root, bg=BG_SECONDARY, height=90)
        header.pack(fill='x', side='top')
        header.pack_propagate(False)  # фиксируем высоту
        
        # Логотип
        logo_path = os.path.join('resources', 'logo.png')
        if os.path.exists(logo_path):
            img = Image.open(logo_path)
            img = img.resize((180, 70), Image.LANCZOS)
            self.logo = ImageTk.PhotoImage(img)
            tk.Label(header, image=self.logo, bg=BG_SECONDARY).pack(
                side='left', padx=20, pady=10
            )
        
        # Заголовок
        tk.Label(
            header,
            text="Каталог обуви",
            font=FONT_TITLE,
            bg=BG_SECONDARY,
            fg='#000000'
        ).pack(side='left', padx=10)
    
    def build_catalog(self):
        """Скроллируемая область с карточками"""
        # Контейнер
        container = tk.Frame(self.root, bg=BG_PRIMARY)
        container.pack(fill='both', expand=True)
        
        # Canvas + Scrollbar
        canvas = tk.Canvas(container, bg=BG_PRIMARY, highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient='vertical', command=canvas.yview)
        
        self.cards_frame = tk.Frame(canvas, bg=BG_PRIMARY)
        self.cards_frame.bind(
            '<Configure>',
            lambda e: canvas.configure(scrollregion=canvas.bbox('all'))
        )
        
        canvas.create_window((0, 0), window=self.cards_frame, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Привязка колеса мыши к скроллу
        canvas.bind_all('<MouseWheel>', lambda e: canvas.yview_scroll(int(-1*(e.delta/120)), 'units'))
        
        # Загрузка данных и отрисовка карточек
        products = get_catalog()
        for product in products:
            self.render_card(product)
    
    def render_card(self, product):
        """Одна карточка товара (пункты 3, 5, 6)"""
        # Пункт 6: подсветка если количество <= 3
        card_bg = product.highlight if product.highlight else BG_SECONDARY
        
        card = tk.Frame(
            self.cards_frame,
            bg=card_bg,
            relief='solid',
            borderwidth=1,
            highlightbackground='#CCCCCC'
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
            anchor='w'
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
            justify='left',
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