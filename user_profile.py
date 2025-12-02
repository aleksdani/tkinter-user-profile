# user_profile.py
import tkinter as tk
from PIL import Image, ImageTk
import os

class UserProfileApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Профиль пользователя (Tkinter)")
        self.root.geometry("250x400")

        # Загрузка изображений
        self.load_images()

        # Создание интерфейса
        self.create_widgets()

    def load_images(self):
        base_path = "images"
        self.skyblue_img = None
        self.profile_img = None

        try:
            skyblue_path = os.path.join(base_path, "skyblue.jfif")
            img = Image.open(skyblue_path)
            self.skyblue_img = ImageTk.PhotoImage(img)
            bg_label = tk.Label(self.root, image=self.skyblue_img)
            bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        except Exception as e:
            print(f"❌ Фон не загружен: {e}")

        try:
            profile_path = os.path.join(base_path, "profile_image.jpg")
            img = Image.open(profile_path)
            img = img.resize((100, 100), Image.Resampling.LANCZOS)
            self.profile_img = ImageTk.PhotoImage(img)
            profile_label = tk.Label(self.root, image=self.profile_img, bg="lightblue")
            profile_label.place(x=80, y=20)
        except Exception as e:
            print(f"❌ Аватар не загружен: {e}")

    def create_widgets(self):
        name_label = tk.Label(self.root, text="Иван Драго", font=("Arial", 20), bg="lightblue")
        name_label.place(x=85, y=140)

        bio_label = tk.Label(self.root, text="Биография", font=("Arial", 17), bg="lightblue")
        bio_label.place(x=15, y=170)

        about_text = "Я инженер-программист с 10-летним опытом создания потрясающего кода."
        about_label = tk.Label(self.root, text=about_text, wraplength=220, justify="left", bg="lightblue")
        about_label.place(x=15, y=190)

        skills_label = tk.Label(self.root, text="Умения", font=("Arial", 17), bg="lightblue")
        skills_label.place(x=15, y=240)

        languages_label = tk.Label(self.root, text="Python | PHP | SQL | JavaScript", bg="lightblue")
        languages_label.place(x=15, y=260)

        exp_label = tk.Label(self.root, text="Опыт", font=("Arial", 17), bg="lightblue")
        exp_label.place(x=15, y=290)

        dev_label = tk.Label(self.root, text="Python Разработчик", bg="lightblue")
        dev_label.place(x=15, y=310)

        dev_date_label = tk.Label(self.root, text="Март 2011 - настоящее время", font=("Arial", 10), bg="lightblue")
        dev_date_label.place(x=15, y=330)

        driver_label = tk.Label(self.root, text="Водитель доставки пиццы", bg="lightblue")
        driver_label.place(x=15, y=350)

        driver_date_label = tk.Label(self.root, text="Авг 2015 - Дек 2017", font=("Arial", 10), bg="lightblue")
        driver_date_label.place(x=15, y=370)

if __name__ == "__main__":
    root = tk.Tk()
    app = UserProfileApp(root)
    root.mainloop()