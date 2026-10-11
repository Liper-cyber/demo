import tkinter as tk
from src.ui.catalog_window import CatalogWindow


def main():
    root = tk.Tk()
    app = CatalogWindow(root)
    root.mainloop()


if __name__ == '__main__':
    main()