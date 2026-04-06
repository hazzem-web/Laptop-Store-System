from tkinter import *
from tkinter import messagebox
import random
import os

# ============================================================
#  Data
# ============================================================
PRODUCTS = {
    "Dell": [
        {"name": "Dell Vostro 3510",   "price": 23000, "specs": "HDD: 1TB\nCPU: i7-1165G7 @ 2.80GHz\nRAM: 16GB\nOS: Windows 11 Pro"},
        {"name": "Dell Latitude 5430", "price": 27000, "specs": "HDD: 512GB SSD\nCPU: i5-11260H 6-Cores\nRAM: 8GB\nOS: Windows 11 Pro"},
        {"name": "Dell Inspiron 5511", "price": 34000, "specs": "HDD: 512GB SSD\nCPU: i7-11800H\nRAM: 16GB\nOS: Windows 11 Pro"},
        {"name": "Dell G15-5511",      "price": 47000, "specs": "HDD: 512GB SSD\nCPU: i7-11800H\nRAM: 16GB\nGPU: RTX 3060\nOS: Windows 11"},
        {"name": "Dell Inspiron 5406", "price": 38750, "specs": "HDD: 512GB SSD\nCPU: i7-1165G7\nRAM: 16GB\nOS: Windows 11 Pro"},
        {"name": "Dell Vostro 3500",   "price": 35999, "specs": "HDD: 1TB\nCPU: i7-1165G7\nRAM: 16GB\nOS: Windows 11 Pro"},
        {"name": "Dell All in One",    "price": 41186, "specs": "HDD: 1TB\nCPU: i7-1165G7\nRAM: 16GB\nOS: Windows 11 Pro"},
        {"name": "Dell Note Book",     "price": 44400, "specs": "HDD: 1TB\nCPU: i7-1165G7\nRAM: 16GB\nOS: Windows 11 Pro"},
        {"name": "XPS 13 Plus",        "price": 23000, "specs": "HDD: 512GB SSD\nCPU: i7-1260P\nRAM: 16GB\nOS: Windows 11 Pro"},
        {"name": "Inspiron 13",        "price": 20309, "specs": "HDD: 512GB SSD\nCPU: i5-1135G7\nRAM: 8GB\nOS: Windows 11"},
        {"name": "Dell G15 3600",      "price": 17000, "specs": "HDD: 512GB SSD\nCPU: Ryzen 5 4600H\nRAM: 8GB\nOS: Windows 11"},
        {"name": "Dell Latitude 7330", "price": 25000, "specs": "HDD: 512GB SSD\nCPU: i7-1265U\nRAM: 16GB\nOS: Windows 11 Pro"},
        {"name": "Dell Inspiron 12",   "price": 43500, "specs": "HDD: 512GB SSD\nCPU: i7-1255U\nRAM: 16GB\nOS: Windows 11"},
        {"name": "Dell Latitude 3510", "price": 18000, "specs": "HDD: 1TB\nCPU: i5-10210U\nRAM: 8GB\nOS: Windows 10 Pro"},
        {"name": "Dell G15 3510",      "price": 29000, "specs": "HDD: 512GB SSD\nCPU: i7-10870H\nRAM: 16GB\nGPU: RTX 3050\nOS: Windows 11"},
        {"name": "Dell G15 3720",      "price": 30000, "specs": "HDD: 512GB SSD\nCPU: i7-12700H\nRAM: 16GB\nGPU: RTX 3060\nOS: Windows 11"},
        {"name": "Dell 5510 3510",     "price": 28004, "specs": "HDD: 512GB SSD\nCPU: i7-10750H\nRAM: 16GB\nGPU: GTX 1650\nOS: Windows 11"},
        {"name": "Dell Vostro 3520",   "price": 19700, "specs": "HDD: 512GB SSD\nCPU: i5-1235U\nRAM: 8GB\nOS: Windows 11"},
        {"name": "Dell Inspiron 3406", "price": 26000, "specs": "HDD: 512GB SSD\nCPU: i7-1165G7\nRAM: 16GB\nOS: Windows 11"},
        {"name": "Dell Vostro 3401",   "price": 36000, "specs": "HDD: 1TB\nCPU: i5-1135G7\nRAM: 8GB\nOS: Windows 11 Pro"},
        {"name": "Dell Inspiron 5420", "price": 50000, "specs": "HDD: 512GB SSD\nCPU: i7-1260P\nRAM: 16GB\nOS: Windows 11 Pro"},
    ],
    "HP": [
        {"name": "HP ProBook 450",     "price": 23000, "specs": "HDD: 512GB SSD\nCPU: i5-1235U\nRAM: 8GB\nOS: Windows 11 Pro"},
        {"name": "HP 15s",             "price": 27000, "specs": "HDD: 512GB SSD\nCPU: i5-1155G7\nRAM: 8GB\nOS: Windows 11"},
        {"name": "HP Pavilion",        "price": 34000, "specs": "HDD: 512GB SSD\nCPU: i7-1255U\nRAM: 16GB\nOS: Windows 11"},
        {"name": "HP Victus 16",       "price": 47000, "specs": "HDD: 512GB SSD\nCPU: i7-12700H\nRAM: 16GB\nGPU: RTX 3060\nOS: Windows 11"},
        {"name": "HP Victus 15",       "price": 38750, "specs": "HDD: 512GB SSD\nCPU: i5-12450H\nRAM: 8GB\nGPU: GTX 1650\nOS: Windows 11"},
        {"name": "HP ZBook G6",        "price": 35999, "specs": "HDD: 512GB SSD\nCPU: i7-9750H\nRAM: 32GB\nGPU: Quadro T2000\nOS: Windows 11 Pro"},
        {"name": "HP ZBook G3",        "price": 41186, "specs": "HDD: 512GB SSD\nCPU: i7-6700HQ\nRAM: 16GB\nGPU: Quadro M2000M\nOS: Windows 10 Pro"},
        {"name": "HP ZBook 15",        "price": 44400, "specs": "HDD: 512GB SSD\nCPU: i7-8750H\nRAM: 32GB\nGPU: Quadro P2000\nOS: Windows 11 Pro"},
        {"name": "HP Envy x360",       "price": 23000, "specs": "HDD: 512GB SSD\nCPU: Ryzen 7 5700U\nRAM: 16GB\nOS: Windows 11"},
        {"name": "HP Spectre x365",    "price": 20309, "specs": "HDD: 1TB SSD\nCPU: i7-1255U\nRAM: 16GB\nOS: Windows 11"},
        {"name": "HP EliteBook",       "price": 17000, "specs": "HDD: 512GB SSD\nCPU: i5-1235U\nRAM: 8GB\nOS: Windows 11 Pro"},
        {"name": "HP ProBook 450 G9",  "price": 25000, "specs": "HDD: 512GB SSD\nCPU: i7-1255U\nRAM: 16GB\nOS: Windows 11 Pro"},
        {"name": "HP Victus 15 AMD",   "price": 43500, "specs": "HDD: 512GB SSD\nCPU: Ryzen 5 5600H\nRAM: 8GB\nGPU: GTX 1650\nOS: Windows 11"},
        {"name": "HP Victus 15 EQ",    "price": 18000, "specs": "HDD: 512GB SSD\nCPU: Ryzen 7 5800H\nRAM: 16GB\nGPU: RTX 3050\nOS: Windows 11"},
        {"name": "HP Victus 13s",      "price": 29000, "specs": "HDD: 512GB SSD\nCPU: i5-1235U\nRAM: 8GB\nOS: Windows 11"},
        {"name": "HP Victus 12",       "price": 30000, "specs": "HDD: 512GB SSD\nCPU: i7-1165G7\nRAM: 16GB\nOS: Windows 11"},
        {"name": "HP EliteBook 2",     "price": 28004, "specs": "HDD: 512GB SSD\nCPU: i7-1265U\nRAM: 16GB\nOS: Windows 11 Pro"},
        {"name": "HP ZBook G5",        "price": 19700, "specs": "HDD: 512GB SSD\nCPU: i7-8850H\nRAM: 32GB\nGPU: Quadro P2000\nOS: Windows 11 Pro"},
        {"name": "HP ZBook",           "price": 26000, "specs": "HDD: 512GB SSD\nCPU: i7-9750H\nRAM: 16GB\nGPU: Quadro T1000\nOS: Windows 11 Pro"},
        {"name": "HP Pavilion 2",      "price": 36000, "specs": "HDD: 512GB SSD\nCPU: i7-1255U\nRAM: 16GB\nOS: Windows 11"},
        {"name": "HP Pavilion 2xZ",    "price": 50000, "specs": "HDD: 1TB SSD\nCPU: i9-12900H\nRAM: 32GB\nOS: Windows 11"},
    ],
    "Lenovo": [
        {"name": "Lenovo IdeaPad",     "price": 23000, "specs": "HDD: 512GB SSD\nCPU: i7-12650H 10-Cores\nRAM: 16GB\nGPU: RTX 3050 4GB"},
        {"name": "Lenovo Legion 5",    "price": 27000, "specs": "HDD: 512GB SSD\nCPU: Ryzen 7 5800H\nRAM: 16GB\nGPU: RTX 3060 6GB"},
        {"name": "Lenovo Flex",        "price": 34000, "specs": "HDD: 512GB SSD\nCPU: i7-1165G7\nRAM: 16GB\nOS: Windows 11"},
        {"name": "Lenovo IdeaPad A",   "price": 47000, "specs": "HDD: 512GB SSD\nCPU: i7-1255U\nRAM: 16GB\nOS: Windows 11"},
        {"name": "Lenovo ThinkBook",   "price": 38750, "specs": "HDD: 512GB SSD\nCPU: i5-1235U\nRAM: 8GB\nOS: Windows 11 Pro"},
        {"name": "Lenovo L13",         "price": 35999, "specs": "HDD: 512GB SSD\nCPU: i5-1135G7\nRAM: 8GB\nOS: Windows 11 Pro"},
        {"name": "Lenovo V15",         "price": 41186, "specs": "HDD: 1TB\nCPU: i5-1235U\nRAM: 8GB\nOS: Windows 11"},
        {"name": "Lenovo IdeaPad 5",   "price": 44400, "specs": "HDD: 512GB SSD\nCPU: i7-1165G7\nRAM: 16GB\nOS: Windows 11"},
        {"name": "Lenovo V13",         "price": 23000, "specs": "HDD: 512GB SSD\nCPU: i5-10210U\nRAM: 8GB\nOS: Windows 11"},
        {"name": "Lenovo Gaming 3",    "price": 20309, "specs": "HDD: 512GB SSD\nCPU: Ryzen 5 5600H\nRAM: 8GB\nGPU: RTX 3050"},
        {"name": "Lenovo LOQ",         "price": 17000, "specs": "HDD: 512GB SSD\nCPU: i5-13420H\nRAM: 16GB\nGPU: RTX 4050"},
        {"name": "Lenovo S145",        "price": 25000, "specs": "HDD: 1TB\nCPU: i5-8265U\nRAM: 8GB\nOS: Windows 11"},
        {"name": "Lenovo E15",         "price": 43500, "specs": "HDD: 512GB SSD\nCPU: i7-10510U\nRAM: 16GB\nOS: Windows 11 Pro"},
        {"name": "Lenovo Slim 3",      "price": 18000, "specs": "HDD: 512GB SSD\nCPU: i5-1235U\nRAM: 8GB\nOS: Windows 11"},
        {"name": "Lenovo E17",         "price": 29000, "specs": "HDD: 512GB SSD\nCPU: i7-10510U\nRAM: 16GB\nOS: Windows 11 Pro"},
        {"name": "Lenovo V17",         "price": 30000, "specs": "HDD: 1TB\nCPU: i5-1235U\nRAM: 8GB\nOS: Windows 11"},
        {"name": "Lenovo V18",         "price": 28004, "specs": "HDD: 1TB\nCPU: i7-1255U\nRAM: 16GB\nOS: Windows 11"},
    ],
}

BRAND_COLORS = {
    "Dell":   "#0B2F3A",
    "HP":     "#0B2F3A",
    "Lenovo": "#0B2F3A",
}

SAVE_DIR = os.path.join(os.path.expanduser("~"), "LaptopShopBills")


class Shop:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1300x720+50+10")
        self.root.title("Laptop Shop")
        self.root.resizable(False, False)

        # ---- title bar ----
        Label(self.root, text="Laptop Shop", fg="black", bg="#00BFFF",
              font=("Segoe UI", 15, "bold")).pack(fill=X)

        # ---- customer vars ----
        self.name_user  = StringVar()
        self.phone_user = StringVar()
        self.bill_user  = StringVar(value=str(random.randint(1000, 9999)))

        # ---- quantity vars per brand (list of IntVar) ----
        self.qty_vars = {
            brand: [IntVar() for _ in items]
            for brand, items in PRODUCTS.items()
        }

        # ---- total display vars ----
        self.total_vars = {brand: StringVar() for brand in PRODUCTS}

        # ---- computed subtotals (filled in total()) ----
        self.subtotals   = {brand: [] for brand in PRODUCTS}
        self.grand_total = 0.0

        self._build_ui()
        self.welcome()

    # ------------------------------------------------------------------
    def _build_ui(self):
        # ---------- three product columns ----------
        brands   = list(PRODUCTS.keys())
        x_starts = [1, 320, 640]

        for brand, x in zip(brands, x_starts):
            items = PRODUCTS[brand]
            # taller frame for Dell/HP (21 items) vs Lenovo (17)
            h = 684 if len(items) >= 20 else 560
            frame = Frame(self.root, bd=2, width=318, height=h, bg="#0B2F3A")
            frame.place(x=x, y=35)
            frame.pack_propagate(False)

            Label(frame, text=brand, font=("Tajawal", 15, "bold"),
                  bg="white", fg="black").place(x=130, y=0)

            for i, item in enumerate(items):
                y = 40 + i * 30

                # name label
                Label(frame, text=item["name"], font=("Tajawal", 10),
                      bg="#0B2F3A", fg="white").place(x=2, y=y)

                # quantity entry
                Entry(frame, width=4, textvariable=self.qty_vars[brand][i],
                      bd=3, justify=CENTER).place(x=155, y=y)

                # specs button — capture item in closure
                btn_cmd = self._make_spec_cmd(item)
                Button(frame, text="Specs", font=("Tajawal", 9), width=7,
                       height=1, bg="#9E9E9E", command=btn_cmd).place(x=210, y=y)

        # ---------- customer data panel ----------
        F1 = Frame(self.root, bd=2, width=338, height=170, bg="#33A1C9")
        F1.place(x=961, y=35)

        Label(F1, text="Customer Data:", font=("Tajawal", 13, "bold"),
              fg="tomato").place(x=0, y=0)

        for row, (lbl, var) in enumerate([
            ("Customer Name", self.name_user),
            ("Phone Number",  self.phone_user),
            ("Request No.",   self.bill_user),
        ]):
            Label(F1, text=lbl, font=("Tajawal", 11),
                  bg="#33A1C9", fg="black").place(x=0, y=40 + row * 30)
            Entry(F1, textvariable=var, justify="center").place(x=120, y=42 + row * 30)

        Button(F1, text="Search", font=("Tajawal", 10),
               width=8, height=4).place(x=255, y=45)

        Label(F1, text="[Bills]:", font=("Tajawal", 15, "bold"),
              bg="#33A1C9", fg="gold").place(x=135, y=135)

        # ---------- bill textarea ----------
        F3 = Frame(self.root, bd=2, width=338, height=399, bg="black")
        F3.place(x=961, y=205)
        scroll_y = Scrollbar(F3, orient=VERTICAL)
        self.textarea = Text(F3, yscrollcommand=scroll_y.set)
        scroll_y.pack(side=LEFT, fill=Y)
        scroll_y.config(command=self.textarea.yview)
        self.textarea.pack(fill=BOTH, expand=1)

        # ---------- bottom price / action bar ----------
        F4 = Frame(self.root, bd=2, width=657, height=120, bg="#DC143C")
        F4.place(x=641, y=599)

        Button(F4, text="Buy",         width=13, font=("Tajawal", 11),
               bg="#ADFF2F", command=self.total).place(x=0,   y=20)
        Button(F4, text="Create Bill", width=13, font=("Tajawal", 11),
               bg="#ADFF2F", command=self.create_bill).place(x=0,   y=65)
        Button(F4, text="Clear",       width=13, font=("Tajawal", 11),
               bg="#ADFF2F", command=self.clear).place(x=130, y=20)
        Button(F4, text="Exit",        width=13, font=("Tajawal", 11),
               bg="#ADFF2F", command=self.root.quit).place(x=130, y=65)

        labels = ["Total Price — Dell  ", "Total Price — HP   ", "Total Price — Lenovo"]
        for i, (brand, lbl) in enumerate(zip(PRODUCTS.keys(), labels)):
            Label(F4, text=lbl, font=("Tajawal", 11, "bold"),
                  bg="#DC143C", fg="black").place(x=290, y=20 + i * 30)
            Entry(F4, width=24, textvariable=self.total_vars[brand]).place(x=470, y=20 + i * 30)

    # ------------------------------------------------------------------
    @staticmethod
    def _make_spec_cmd(item):
        """إنشاء closure صح عشان متقعش في مشكلة late binding."""
        def cmd():
            messagebox.showinfo(item["name"], item["specs"])
        return cmd

    # ------------------------------------------------------------------
    def welcome(self):
        self.textarea.delete("1.0", END)
        self.textarea.insert(END, "     Welcome to Our Laptop Shop")
        self.textarea.insert(END, "\n====================================")
        self.textarea.insert(END, f"\n\t B.NUM : {self.bill_user.get()}")
        self.textarea.insert(END, f"\n\t NAME  : {self.name_user.get()}")
        self.textarea.insert(END, f"\n\t PHONE : {self.phone_user.get()}")
        self.textarea.insert(END, "\n====================================")
        self.textarea.insert(END, "\nPrice\t\tQty\t\tItem")
        self.textarea.insert(END, "\n====================================")

    # ------------------------------------------------------------------
    def total(self):
        self.grand_total = 0.0
        for brand, items in PRODUCTS.items():
            brand_total = 0.0
            self.subtotals[brand] = []
            for i, item in enumerate(items):
                qty = self.qty_vars[brand][i].get()
                sub = qty * item["price"]
                self.subtotals[brand].append(sub)
                brand_total += sub
            self.grand_total += brand_total
            self.total_vars[brand].set(f"{brand_total:,.0f} L.E")

    # ------------------------------------------------------------------
    def clear(self):
        for brand in PRODUCTS:
            for var in self.qty_vars[brand]:
                var.set(0)
            self.total_vars[brand].set("")
        self.name_user.set("")
        self.phone_user.set("")
        self.bill_user.set("")
        self.grand_total = 0.0

    # ------------------------------------------------------------------
    def create_bill(self):
        if not self.name_user.get() or not self.phone_user.get():
            messagebox.showerror("Error", "Name and phone number cannot be empty.")
            return

        # check something is selected
        any_selected = any(
            self.qty_vars[brand][i].get() > 0
            for brand, items in PRODUCTS.items()
            for i in range(len(items))
        )
        if not any_selected:
            messagebox.showerror("Error", "Please select at least one item.")
            return

        # make sure totals are calculated
        self.total()
        self.welcome()

        for brand, items in PRODUCTS.items():
            for i, item in enumerate(items):
                qty = self.qty_vars[brand][i].get()
                if qty > 0:
                    sub = self.subtotals[brand][i]
                    self.textarea.insert(END, f"\n {sub:>10,.0f}\t{qty}\t{item['name']}")

        self.textarea.insert(END, "\n------------------------------------")
        self.textarea.insert(END, f"\n\t TOTAL = {self.grand_total:,.0f} L.E")
        self.textarea.insert(END, "\n====================================")

        self._save_bill()

    # ------------------------------------------------------------------
    def _save_bill(self):
        answer = messagebox.askyesno("Save", "Save this bill to a file?")
        if not answer:
            return
        os.makedirs(SAVE_DIR, exist_ok=True)
        filepath = os.path.join(SAVE_DIR, f"{self.bill_user.get()}.txt")
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(self.textarea.get("1.0", END))
            messagebox.showinfo("Saved", f"Bill saved:\n{filepath}")
        except Exception as e:
            messagebox.showerror("Save Error", str(e))


# ------------------------------------------------------------------
if __name__ == "__main__":
    root = Tk()
    Shop(root)
    root.mainloop()