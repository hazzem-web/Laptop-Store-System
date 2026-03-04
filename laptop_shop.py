from tkinter import *
from tkinter import messagebox 
import webbrowser
import os
import sys
pro = Tk ()
pro.geometry("800x450+80+50")
pro.resizable(False , False)
pro.title('Laptop Shop')
pro.iconbitmap("D:\\lap.ico")
title = Label(pro,text = "Laptop Shop System" , fg = "gold" , bg = "black")
title.pack(fill = X)
u1= "https://www.facebook.com"
u2= "url-instagram"
u3= "url-whatsapp"
def open1() :
    webbrowser.open_new(u1)
def open2() :
    webbrowser.open_new(u2)    
def open3() :
    webbrowser.open_new(u3)     
def about1():
    messagebox.showinfo("About Program", "Laptop Shop Project Using Python (Tkinter)")
def about2():
    messagebox.showinfo("Developers", "Hazzem Mohammed \n Ahmed Adel\n Eman Elsharkawy")     
#=====================Login Variables=================
user1= "hazzem"
pass1= "12345678"
user2= "eman"
pass2= "11111111"
user3= "ahmed"
pass3= "00000000"    

def log():
    user= En1.get()
    password =En2.get()
    if   user == user1 and password == pass1 or  user == user2 and password == pass2 or user == user3 and password == pass3:         
         pro.destroy()
         import pro1  
  
    elif user == "" or password == "" :  
         messagebox.Message("Error", "username or password may not be empty")     
    else:
         messagebox.showerror("Error", "Invalid Data")   
    
F1 = Frame(pro , width=230 , height =420 , bg="#0B2F3A")
F1.place(x=570, y=40)
title1 = Label(F1 , text="Laptop Shop Project" , bg="#0B2F3A" , fg="white" , font=("tajawal",14,"bold"))
title1.place(x=20, y= 3)
title2 = Label(F1 , text="Leader: Hazzem Mohamed" , bg="#0B2F3A" , fg="white" , font=("tajawal",11,"bold"))
title2.place(x=0, y= 35)
title2 = Label(F1 , text="Supervisor1: Ahmed Adel\n" , bg="#0B2F3A" , fg="white" , font=("tajawal",9,"bold"), justify="center")
title2.place(x=0, y= 60)
title4 = Label(F1 , text="Supervisor2: Eman Elsharkawy" , bg="#0B2F3A" , fg="white" , font=("tajawal",9,"bold"), justify="center")
title4.place(x=0, y= 80)
title3 = Label(F1 , text="Our Sites" , bg="#0B2F3A" , fg="white" , font=("tajawal",12,"bold"))
title3.place(x=76, y= 105)
B1=Button(F1 , text="Facebook", width=20 , bg="#DBA901" , fg="white" , font=("tajawal",12,"bold"), command=open1)
B1.place(x=10, y= 130)
B2=Button(F1 , text="Instagram", width=20 , bg="#DBA901" , fg="white" , font=("tajawal",12,"bold"), command=open2)
B2.place(x=10, y= 177)
B3=Button(F1 , text="Whatsapp", width=20 , bg="#DBA901" , fg="white" , font=("tajawal",12,"bold"), command=open3)
B3.place(x=10, y= 225)
B4=Button(F1 , text="About Program", width=20 , bg="#DBA901" , fg="white" , font=("tajawal",12,"bold"), command=about1)
B4.place(x=10, y= 272)
B5=Button(F1 , text="About Developers", width=20 , bg="#DBA901" , fg="white" , font=("tajawal",12,"bold"), command=about2)
B5.place(x=10, y= 318)
B6=Button(F1 , text="Close Program", width=20 , bg="#DBA901" , fg="white" , font=("tajawal",12,"bold"), command=quit)
B6.place(x=10, y= 365)
lap= PhotoImage(file="D:\\1.png")
imo= Label(pro, image=lap)
imo.place(x=30, y=30)
F2= Frame(pro, width=570, height=120, bg="#0B2F3A")
F2.place(x=0,y=330)
lap1 = PhotoImage(file="D:\\2.png")
imo1=Label(pro,image=lap1)
imo1.place(x=450, y=335, width=110, height=110)
L1= Label(F2, text="Username", fg="gold", bg="#0B2F3A", font=("tajawal",12))
L1.place(x=140, y=25)
L2= Label(F2, text="Password", fg="gold", bg="#0B2F3A", font=("tajawal",12))
L2.place(x=140, y=70)
En1 = Entry(F2, font=("tajawal",12) , justify="center")
En1.place(x=230, y=26)
En2 = Entry(F2, font=("tajawal",12) , justify="center")
En2.place(x=230, y=71)
B=Button(F2, text="Login", bg="#DBA901", font=("tajawal", 12) , width=12, height=10, command=log)
B.place(x=0, y=-40)
pro.mainloop()