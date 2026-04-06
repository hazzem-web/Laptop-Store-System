# 🖥️ Laptop Shop System

A desktop POS (Point of Sale) application for managing laptop sales,
built with **Python** and **Tkinter**.

## ✨ Features

- 🔐 Login system with multi-user support & password masking
- 📦 Browse **59 laptops** across 3 brands — Dell, HP, Lenovo
- 🔍 View full specs for each laptop
- 🧾 Auto-generate itemized bills with grand total
- 💾 Save bills as `.txt` files to `~/LaptopShopBills/`
- 🔢 Random bill number generation per session
- 🖼️ Images loaded from `images/` folder (works on any machine)

## 🗂️ Project Structure

```
laptop-shop/
├── images/
│   ├── 0.ico
│   ├── 1.png
│   ├── 2.png
│   ├── 3.png
│   ├── 4.png
│   └── lap.ico
├── laptop_shop.py   # Login window (entry point)
├── pro1.py          # Main shop window
└── README.md
```

## 🚀 Getting Started

### Requirements

- Python 3.x
- Tkinter (included with Python by default)

### Run

```bash
python laptop_shop.py
```

### Default Credentials

| Username | Password |
|----------|----------|
| hazzem   | 12345678 |
| eman     | 11111111 |
| ahmed    | 00000000 |

## 🏪 Supported Brands

| Brand  | Models |
|--------|--------|
| Dell   | 21     |
| HP     | 21     |
| Lenovo | 17     |

## 💾 Bill Storage

Bills are saved automatically as `.txt` files in:

```
~/LaptopShopBills/<bill_number>.txt
```

## 🛠️ Tech Stack

- **Language:** Python 3
- **GUI:** Tkinter
- **Storage:** Local `.txt` files

## 👥 Team

| Role      | Name              |
|-----------|-------------------|
| Leader / Developer   | Hazzem Mohamed    |
| Developer | Ahmed Adel        |
| Developer | Eman Elsharkawy   |

---

> Built as a university project — Kafr El-Sheikh University, CS Dept.
>
> © 2024