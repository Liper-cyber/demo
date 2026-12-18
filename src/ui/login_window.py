import tkinter as tk
from src.utils.image_loader import loader_image
from src.services.auth_service import authenticate
from src.ui.catalog_window import CatalogWindow
from src.utils.style import ACENT , FONT , BG_SECONDARY , FONT_BOLD , FONT_TITLE , LOWCOUNT


class LoginWindow:
    """Окно входа. Авторизация только по логину (без пароля)."""

    def __init__(self , root: tk.Tk):
        self.root = root
        self.root.title('Чудо обувь - Вход')
        self.root.geometry("500x500")
        self.root.configure(bg=BG_SECONDARY)
        self.root.resizable(False , False)
        self.root.iconbitmap('resources/Чудо Обувь.ico')

        self.build_login_menu()


    def build_login_menu(self):
        container = tk.Frame(self.root , bg=BG_SECONDARY)
        container.pack(anchor='center')

        # Логотип
        self.logo = loader_image("resources/Чудо Обувь.png" , (60 , 60))
        tk.Label(container , image=self.logo , bg=BG_SECONDARY).pack(pady=(10 , 15))

        tk.Label(container , text="Вход в систему" , font=FONT_TITLE , bg=BG_SECONDARY).pack(pady=(0 , 20))

        # Поле логина
        form = tk.Frame(container , bg=BG_SECONDARY)
        form.pack(pady=(0 , 5))

        tk.Label(form , text="Логин:" , font=FONT_BOLD , bg=BG_SECONDARY , width=10).pack(side='left')

        self.entry_login = tk.Entry(form , font=FONT , width=25)
        self.entry_login.pack(side='left')

        # Метка ошибки
        self.lable_error = tk.Label(container , text="" , font=FONT , fg=LOWCOUNT , bg=BG_SECONDARY)
        self.lable_error.pack(pady=(5 , 5))

        # Кнопка входа
        btn_login = tk.Button(
            container , text="Войти" , font=FONT_BOLD ,
            bg=ACENT , fg="#FFFFFF" , activebackground=ACENT , activeforeground="#FFFFFF" ,
            padx=25 , pady=8 , command=self._on_login
        )
        btn_login.pack(pady=(5 , 0))

        self.entry_login.focus_set()

    def _on_login(self):
        login = self.entry_login.get().strip()

        if not login:
            self.lable_error.config(text="Введите логин.")
            return

        user = authenticate(login)
        if user is None:
            self.lable_error.config(text="Пользователь не найден. Проверьте логин.")
            self.entry_login.select_range(0 , 'end')
            return

        # Успешный вход: заменяем окно входа окном каталога в том же корне Tk
        for widget in self.root.winfo_children():
            widget.destroy()
        CatalogWindow(self.root , user)