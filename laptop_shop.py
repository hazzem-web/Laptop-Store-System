from tkinter import *
from tkinter import messagebox
import webbrowser
import subprocess
import sys
import os

# ============================================================
#  USERS — في production حط دي في database أو config مشفر
# ============================================================
USERS = {
    "hazzem": "12345678",
    "eman":   "11111111",
    "ahmed":  "00000000",
}

LINKS = {
    "Facebook":  "https://www.facebook.com",
    "Instagram": "https://www.instagram.com",
    "WhatsApp":  "https://wa.me/",
}

BASE_DIR    = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR  = os.path.join(BASE_DIR, "images")
SHOP_SCRIPT = os.path.join(BASE_DIR, "pro1.py")


def load_image(filename):
    """تحميل صورة من فولدر images — بترجع None لو مش موجودة."""
    path = os.path.join(IMAGES_DIR, filename)
    if os.path.exists(path):
        return PhotoImage(file=path)
    return None


class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x450+80+50")
        self.root.resizable(False, False)
        self.root.title("Laptop Shop — Login")

        self._load_assets()
        self._build_ui()

    # ------------------------------------------------------------------
    def _load_assets(self):
        """تحميل الأيقونة والصور من فولدر images."""
        ico_path = os.path.join(IMAGES_DIR, "lap.ico")
        if os.path.exists(ico_path):
            try:
                self.root.iconbitmap(ico_path)
            except Exception:
                pass

        # لازم نخليهم instance variables عشان متتمسحش من الذاكرة
        self.img_main  = load_image("1.png")  # الصورة الكبيرة يسار
        self.img_small = load_image("2.png")  # الصورة الصغيرة يمين تحت

    # ------------------------------------------------------------------
    def _build_ui(self):
        # ---- title bar ----
        Label(self.root, text="Laptop Shop System",
              fg="gold", bg="black",
              font=("Tajawal", 14, "bold")).pack(fill=X)

        # ---- صورة الـ laptop الكبيرة (يسار) ----
        if self.img_main:
            Label(self.root, image=self.img_main, bg="white").place(x=30, y=30)

        # ---- info / nav panel (يمين) ----
        F1 = Frame(self.root, width=230, height=420, bg="#0B2F3A")
        F1.place(x=570, y=40)

        Label(F1, text="Laptop Shop Project", bg="#0B2F3A", fg="white",
              font=("Tajawal", 14, "bold")).place(x=10, y=3)
        Label(F1, text="Leader: Hazzem Mohamed", bg="#0B2F3A", fg="white",
              font=("Tajawal", 11, "bold")).place(x=0, y=35)
        Label(F1, text="Dev: Ahmed Adel", bg="#0B2F3A", fg="white",
              font=("Tajawal", 9, "bold")).place(x=0, y=58)
        Label(F1, text="Dev: Eman Elsharkawy", bg="#0B2F3A", fg="white",
              font=("Tajawal", 9, "bold")).place(x=0, y=78)
        Label(F1, text="Our Sites", bg="#0B2F3A", fg="white",
              font=("Tajawal", 12, "bold")).place(x=70, y=105)

        btn_y = 130
        for name, url in LINKS.items():
            Button(F1, text=name, width=20, bg="#DBA901", fg="white",
                   font=("Tajawal", 12, "bold"),
                   command=self._open_url(url)).place(x=10, y=btn_y)
            btn_y += 47

        Button(F1, text="About Program", width=20, bg="#DBA901", fg="white",
               font=("Tajawal", 12, "bold"),
               command=lambda: messagebox.showinfo(
                   "About", "Laptop Shop Project — Python (Tkinter)"
               )).place(x=10, y=btn_y)
        btn_y += 47

        Button(F1, text="About Developers", width=20, bg="#DBA901", fg="white",
               font=("Tajawal", 12, "bold"),
               command=lambda: messagebox.showinfo(
                   "Developers", "Hazzem Mohammed\nAhmed Adel\nEman Elsharkawy"
               )).place(x=10, y=btn_y)
        btn_y += 47

        Button(F1, text="Close Program", width=20, bg="#DBA901", fg="white",
               font=("Tajawal", 12, "bold"),
               command=self.root.quit).place(x=10, y=btn_y)

        # ---- login form (تحت) ----
        F2 = Frame(self.root, width=570, height=120, bg="#0B2F3A")
        F2.place(x=0, y=330)

        # ---- صورة الـ laptop الصغيرة (يمين تحت) ----
        if self.img_small:
            Label(self.root, image=self.img_small, bg="#0B2F3A").place(
                x=450, y=335, width=110, height=110
            )

        Label(F2, text="Username", fg="gold", bg="#0B2F3A",
              font=("Tajawal", 12)).place(x=140, y=25)
        Label(F2, text="Password", fg="gold", bg="#0B2F3A",
              font=("Tajawal", 12)).place(x=140, y=70)

        self.entry_user = Entry(F2, font=("Tajawal", 12), justify="center")
        self.entry_user.place(x=230, y=26)

        self.entry_pass = Entry(F2, font=("Tajawal", 12), justify="center", show="*")
        self.entry_pass.place(x=230, y=71)

        # Enter key للوجين
        self.root.bind("<Return>", lambda e: self._login())

        Button(F2, text="Login", bg="#DBA901", font=("Tajawal", 12),
               width=12, height=3, command=self._login).place(x=10, y=10)

    # ------------------------------------------------------------------
    @staticmethod
    def _open_url(url):
        def handler():
            webbrowser.open_new(url)
        return handler

    # ------------------------------------------------------------------
    def _login(self):
        username = self.entry_user.get().strip()
        password = self.entry_pass.get().strip()

        if not username or not password:
            messagebox.showerror("Error", "Username and password cannot be empty.")
            return

        if USERS.get(username) == password:
            self.root.destroy()
            subprocess.Popen([sys.executable, SHOP_SCRIPT])
        else:
            messagebox.showerror("Error", "Invalid username or password.")
            self.entry_pass.delete(0, END)
            self.entry_pass.focus()


# ------------------------------------------------------------------
if __name__ == "__main__":
    root = Tk()
    LoginWindow(root)
    root.mainloop()