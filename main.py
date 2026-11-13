import tkinter as tk
from src.ui.catalog_window import CatalogWindow


def main():
    root = tk.Tk()
    app = CatalogWindow(root)
    root.mainloop()


if __name__ == '__main__':
    main()
# from datetime import date , timedelta

# def get_pervision_mouth_range():
#     today = date.today()
#     first_day_this_mouth = today.replace(day=1)
#     end_day_after_mouth = first_day_this_mouth - timedelta(days=1)
#     first_day_after_mouth = end_day_after_mouth.replace(day=1)
#     print(first_day_after_mouth)

# get_pervision_mouth_range()