from tkinter import *
import math , random , os
from tkinter import messagebox
class Shop:
    def __init__ (self,root):
        self.root=root
        self.root.geometry("1300x720+50+10")
        self.root.title("Laptop Shop")
        self.root.resizable(False, False)
        title = Label(self.root, text="Laptop Shop", fg="black", bg="#00BFFF", font=("segue ui", 15 , "bold"))
        title.pack(fill=X)     
#====================[Variables]=======================
        #=======================Dell=================
        self.dell1= IntVar()
        self.dell2= IntVar()
        self.dell3= IntVar()
        self.dell4= IntVar()
        self.dell5= IntVar()
        self.dell6= IntVar()
        self.dell7= IntVar()
        self.dell8= IntVar()
        self.dell9= IntVar()
        self.dell10= IntVar()
        self.dell11= IntVar()
        self.dell12= IntVar()
        self.dell13= IntVar()
        self.dell14= IntVar()
        self.dell15= IntVar()
        self.dell16= IntVar()
        self.dell17= IntVar()
        self.dell18= IntVar()
        self.dell19= IntVar()
        self.dell20= IntVar()   
        self.dell21= IntVar()    
        #====================hp==================
        self.hp1= IntVar()
        self.hp2= IntVar()
        self.hp3= IntVar()
        self.hp4= IntVar()
        self.hp5= IntVar()
        self.hp6= IntVar()
        self.hp7= IntVar()
        self.hp8= IntVar()
        self.hp9= IntVar()
        self.hp10= IntVar()
        self.hp11= IntVar()
        self.hp12= IntVar()
        self.hp13= IntVar()
        self.hp14= IntVar()
        self.hp15= IntVar()
        self.hp16= IntVar()
        self.hp17= IntVar()
        self.hp18= IntVar()
        self.hp19= IntVar()
        self.hp20= IntVar()   
        self.hp21= IntVar() 
        #==================Lenovo=============
        self.Lenovo1= IntVar()
        self.Lenovo2= IntVar()
        self.Lenovo3= IntVar()
        self.Lenovo4= IntVar()
        self.Lenovo5= IntVar()
        self.Lenovo6= IntVar()
        self.Lenovo7= IntVar()
        self.Lenovo8= IntVar()
        self.Lenovo9= IntVar()
        self.Lenovo10= IntVar()
        self.Lenovo11= IntVar()
        self.Lenovo12= IntVar()
        self.Lenovo13= IntVar()
        self.Lenovo14= IntVar()
        self.Lenovo15= IntVar()
        self.Lenovo16= IntVar()
        self.Lenovo17= IntVar()          
        #=====================Data Variables=====================
        self.name_user = StringVar()
        self.phone_user= StringVar()
        self.bill_user= StringVar() 
        x= random.randint(1000,9999)
        self.bill_user.set(str(x))            
        #==========================Total Price Variables==================
        self.dell = StringVar()
        self.hp= StringVar()
        self.lenovo = StringVar()
        #==============CUSTOMER DATA============    
        F1 = Frame(root,bd=2, width=338, height=170, bg="#33A1C9")
        F1.place(x=961 ,y=35)
        tit= Label(F1, text="Customer Data: ", font=("tajawal",13,"bold"), fg="tomato")
        tit.place(x=0 ,y=0)
        name= Label(F1, text="Customer Name", font=("tajawal",11),bg="#33A1C9", fg="black")
        name.place(x=-3, y=40)        
        number= Label(F1, text="Phone Number", font=("tajawal",11),bg="#33A1C9", fg="black")
        number.place(x=-3, y=70) 
        num= Label(F1, text="Request Number", font=("tajawal",11),bg="#33A1C9", fg="black")
        num.place(x=-3, y=100)          
           
        Ent_name= Entry(F1, textvariable=self.name_user, justify="center")
        Ent_name.place(x=120, y=42)
        Ent_number= Entry(F1, textvariable=self.phone_user, justify="center")
        Ent_number.place(x=120, y=72)
        Ent_num= Entry(F1, textvariable=self.bill_user, justify="center")
        Ent_num.place(x=120, y=102)
        btn_customer = Button(F1, text="Search", font=("tajawal", 10,), width=8, height=4)
        btn_customer.place(x=255, y=45)
        #=================fatora: bill===================
        tidd= Label(F1, text = "[bills]: ", font=("tajawal", 15, "bold"), bg="#33A1C9", fg="gold")
        tidd.place(x=135 ,y=135)
        F3= Frame(root, bd=2, width=338, height=399, bg="black")
        F3.place(x=961, y=205)
        scroll_y= Scrollbar(F3, orient=VERTICAL)
        self.textarea= Text(F3, yscrollcommand=scroll_y.set) 
        scroll_y.pack(side=LEFT, fill=Y)
        scroll_y.config(command=self.textarea.yview)
        self.textarea.pack(fill=BOTH, expand=1)
        #==============price=====================
        F4= Frame(root, bd=2, width=657, height=120, bg="#DC143C")
        F4.place(x=641, y=599)
        buy=Button(F4, text="Buy", width=13, height=1, font=("tajawal" ,11), bg="#ADFF2F", command=self.total)
        buy.place(x=0 ,y=20)
        fatora=Button(F4, text="Create bill", width=13, height=1, font=("tajawal" ,11), bg="#ADFF2F", command= self.create_bill)
        fatora.place(x=0, y=65)
        clear= Button(F4, text="Clear", width=13, height=1, font=("tajawal" ,11), bg="#ADFF2F", command=self.clear)
        clear.place(x=130, y=20)
        exit= Button(F4, text="Exit", width=13, height=1, font=("tajawal" ,11), bg="#ADFF2F" ,command=quit)
        exit.place(x=130, y=65)   
        #=============Items[1]===================
        FF1= Frame(root, bd=2, width=318, height=684, bg="#0B2F3A")
        FF1.place(x=1, y=35)
        t=Label(FF1, text="Dell", font=("tajawal", 15, "bold"), bg="white", fg="black")
        t.pack(fill=X)
        t.place(x=136 ,y=0)
        #===============[Dell]=============================
        dell1=  Label(FF1, text="Dell Vostro 3510", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell1.place(x=0, y=44)
        dell2=  Label(FF1, text="Dell Latitude5430", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell2.place(x=0, y=72)
        dell3=  Label(FF1, text="Dell Inspiron5511",font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell3.place(x=0, y=102)
        dell4=  Label(FF1, text="Dell G15-5511", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell4.place(x=0, y=134)
        dell5=  Label(FF1, text="Dell Inspiron 54", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell5.place(x=0, y=163)
        dell6=  Label(FF1, text="Dell Vostro 350", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell6.place(x=0, y=193)
        dell7=  Label(FF1, text="Dell All in one", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell7.place(x=0, y=225)   
        dell8=  Label(FF1, text="Dell Note Book", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell8.place(x=0, y=258) 
        dell9=  Label(FF1, text="Xps 13 plus", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell9.place(x=0, y=290)   
        dell10= Label(FF1, text="inspiron 13", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell10.place(x=0, y=320)  
        dell11= Label(FF1, text="Dell G15 3600", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell11.place(x=0, y=350)
        dell12= Label(FF1, text="Dell Latitude 73", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell12.place(x=0, y=380)
        dell13= Label(FF1, text="Dell Inspiron 12", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell13.place(x=0, y=410)
        dell14= Label(FF1, text="Dell Latitude 35", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell14.place(x=0, y=440) 
        dell15= Label(FF1, text="Dell G15 3510", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell15.place(x=0, y=470)  
        dell16= Label(FF1, text="Dell G15 3720", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell16.place(x=0, y=500)
        dell17= Label(FF1, text="Dell 5510 3510", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell17.place(x=0, y=530)
        dell18= Label(FF1, text="Dell Vostro 3520", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell18.place(x=0, y=560)    
        dell19= Label(FF1, text="Dell Inspiron 34", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell19.place(x=0, y=590)  
        dell20= Label(FF1, text="Dell Vostro 3401", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell20.place(x=0, y=620)
        dell21= Label(FF1, text="Dell Inspiron 54", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        dell21.place(x=0, y=650)        
        #=============Items[2]===================
        FF2= Frame(root, bd=2, width=318, height=684, bg="#0B2F3A")
        FF2.place(x=320, y=35)
        t2= Label(FF2, text="hp", font=("tajawal", 15, "bold"), bg="white", fg="black")
        t2.place(x=140, y=0)
        #=======================[hp]=======================
        hp1=  Label(FF2, text="HP probook 450", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp1.place(x=10, y=40)
        hp2=  Label(FF2, text="HP 15s", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp2.place(x=10, y=72)
        hp3=  Label(FF2, text="HP Pavilion", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp3.place(x=10, y=102)
        hp4=  Label(FF2, text="HP Victus 16", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp4.place(x=10, y=134)
        hp5=  Label(FF2, text="HP Victus 15", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp5.place(x=10, y=163)
        hp6=  Label(FF2, text="HP ZBook G6", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp6.place(x=10, y=193)
        hp7=  Label(FF2, text="HP ZBook G3", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp7.place(x=10, y=225)   
        hp8=  Label(FF2, text="HP ZBook 15", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp8.place(x=10, y=258) 
        hp9=  Label(FF2, text="HP envy x360", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp9.place(x=10, y=290)   
        hp10= Label(FF2, text="HP Spectre x365", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp10.place(x=10, y=320)  
        hp11= Label(FF2, text="HP Elite Book", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp11.place(x=10, y=350)
        hp12= Label(FF2, text="HP Probook 450", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp12.place(x=10, y=380)
        hp13= Label(FF2, text="HP Victus15 AM", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp13.place(x=10, y=410)
        hp14= Label(FF2, text="HP victus 15 eq", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp14.place(x=10, y=440) 
        hp15= Label(FF2, text="HP Victus13s", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp15.place(x=10, y=470)  
        hp16= Label(FF2, text="HP Victus12", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp16.place(x=10, y=500)
        hp17= Label(FF2, text="HP Elite Book2", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp17.place(x=10, y=530)
        hp18= Label(FF2, text="HP ZBOOK G5", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp18.place(x=10, y=560)    
        hp19= Label(FF2, text="HP ZBOOK", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp19.place(x=10, y=590)  
        hp20= Label(FF2, text="HP Pavalion", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp20.place(x=10, y=620)
        hp21= Label(FF2, text="HP Pavailion 2*z", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        hp21.place(x=10, y=650)    
        #=============Items[3]===================
        FF3= Frame(root, bd=2, width=318, height=560, bg="#0B2F3A")
        FF3.place(x=640, y=35)
        t3= Label(FF3, text="Lenovo", font=("tajawal", 15, "bold"), bg="white", fg="black")
        t3.place(x=120, y=0)        
        #====================[Lenovo]=====================
        lenovo1=  Label(FF3, text="Lenovo IdeaPad", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo1.place(x=10, y=45)
        lenovo2=  Label(FF3, text="Lenovo Legion 5", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo2.place(x=10, y=72)
        lenovo3=  Label(FF3, text="Lenovo Flex", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo3.place(x=10, y=102)
        lenovo4=  Label(FF3, text="Lenovo IdeaPadA ", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo4.place(x=10, y=134)
        lenovo5=  Label(FF3, text="Lenovo thinkBook", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo5.place(x=10, y=163)
        lenovo6=  Label(FF3, text="Lenovo L13", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo6.place(x=10, y=193)
        lenovo7=  Label(FF3, text="Lenovo V_15", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo7.place(x=10, y=225)   
        lenovo8=  Label(FF3, text="Lenovo ideapad5", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo8.place(x=10, y=258) 
        lenovo9=  Label(FF3, text="Lenovo V-13", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo9.place(x=10, y=290)   
        lenovo10= Label(FF3, text="Lenovo Gaming", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo10.place(x=10, y=320)  
        lenovo11= Label(FF3, text="Lenovo LOQ", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo11.place(x=10, y=350)
        lenovo12= Label(FF3, text="Lenovo S-145", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo12.place(x=10, y=380)
        lenovo13= Label(FF3, text="Lenovo E-15", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo13.place(x=10, y=410)
        lenovo14= Label(FF3, text="Lenovo Slim-3", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo14.place(x=10, y=440) 
        lenovo15= Label(FF3, text="Lenovo E-17", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo15.place(x=10, y=470)  
        lenovo16= Label(FF3, text="Lenovo V_17", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo16.place(x=10, y=500)
        lenovo17= Label(FF3, text="Lenovo V_18", font=("tajawal", 11) ,bg="#0B2F3A", fg="white")
        lenovo17.place(x=10, y=530) 
        total1 = Label(F4, text="Total Price Of Dell       ", font=("tajawal", 11, "bold"), bg="#DC143C", fg="black")
        total1.place(x=330,y=20)
        total2 = Label(F4, text="Total Price Of hp         ", font=("tajawal", 11, "bold"), bg="#DC143C", fg="black")
        total2.place(x=330,y=50)
        total3 = Label(F4, text="Total Price Of Lenovo ", font=("tajawal", 11, "bold"), bg="#DC143C", fg="black")
        total3.place(x=330,y=80)
        ento1 = Entry(F4, width=24, textvariable=self.dell)
        ento1.place(x=500, y=20)
        ento2 = Entry(F4, width=24, textvariable=self.hp)
        ento2.place(x=500, y=50)
        ento3 = Entry(F4, width=24, textvariable=self.lenovo)
        ento3.place(x=500, y=80)
        #=================specifications===================
        #=====================Dell===========================
        def d_spec1():
           messagebox.showinfo("Dell Vostro 3510", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro")
        def d_spec2():
           messagebox.showinfo("Dell Latitude5430", "Hard Disk: 512GB SSD\nProcessor: 11th Intel Core i5-11260H 6-Cores\nRam: 8.00GB\nWindows: Windows 11 Pro")      
        def d_spec3():
           messagebox.showinfo("Dell Inspiron5511", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec4():
           messagebox.showinfo("Dell G15-5511", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec5():
           messagebox.showinfo("Dell Inspiron 5406", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec6():
           messagebox.showinfo("Dell Vostro 3500", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec7():
           messagebox.showinfo("Dell All in one", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec8():
           messagebox.showinfo("Dell Note Book", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec9():
           messagebox.showinfo("Xps 13 plus", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec10():
           messagebox.showinfo("inspiron 13", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec11():
           messagebox.showinfo("Dell G15 3600", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec12():
           messagebox.showinfo("Dell Latitude 7330", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec13():
           messagebox.showinfo("Dell Inspiron 12", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec14():
           messagebox.showinfo("Dell Latitude 3510", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec15():
           messagebox.showinfo("Dell G15 3510", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec16():
           messagebox.showinfo("Dell G15 3720", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec17():
           messagebox.showinfo("Dell 5510 3510", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec18():
           messagebox.showinfo("Dell Vostro 3520", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec19():
           messagebox.showinfo("Dell Inspiron 3406", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec20():
           messagebox.showinfo("Dell Vostro 3401", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def d_spec21():
           messagebox.showinfo("Dell Inspiron 5420", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        #=============================hp============================   
        def h_spec1():
           messagebox.showinfo("HP probook 450", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro")
        def h_spec2():
           messagebox.showinfo("HP 15s", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro")     
        def h_spec3():
           messagebox.showinfo("HP Pavilion", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec4():
           messagebox.showinfo("HP Victus 16", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec5():
           messagebox.showinfo("HP Victus 15", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec6():
           messagebox.showinfo("HP ZBook G6", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec7():
           messagebox.showinfo("HP ZBook G3", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec8():
           messagebox.showinfo("HP ZBook 15", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec9():
           messagebox.showinfo("HP envy x360", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec10():
           messagebox.showinfo("HP Spectre x365", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec11():
           messagebox.showinfo("HP Elite Book", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec12():
           messagebox.showinfo("HP Probook 450", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec13():
           messagebox.showinfo("HP Victus15 AMD", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec14():
           messagebox.showinfo("HP victus 15 eq", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec15():
           messagebox.showinfo("HP Victus13s", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec16():
           messagebox.showinfo("HP Victus12", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec17():
           messagebox.showinfo("HP Elite Book2", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec18():
           messagebox.showinfo("HP ZBOOK G5", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec19():
           messagebox.showinfo("HP ZBOOK", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec20():
           messagebox.showinfo("HP Pavalion", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def h_spec21():
           messagebox.showinfo("HP Pavailion 2*z", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro")     
        #=================Lenovo===============   
        def l_spec1():
           messagebox.showinfo("Lenovo IdeaPad ", "Hard Disk: 512GB\nProcessor: Intel Core i7-12650H 10-Cores\nRam: 16GB\nGraphics Card: NVIDIA GeForce RTX 3050 4GB GDDR6 ")
        def l_spec2():
           messagebox.showinfo("Lenovo Legion 5", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro")     
        def l_spec3():
           messagebox.showinfo("Lenovo Flex", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def l_spec4():
           messagebox.showinfo("Lenovo IdeaPad A", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def l_spec5():
           messagebox.showinfo("Lenovo thinkBook", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def l_spec6():
           messagebox.showinfo("Lenovo L13", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def l_spec7():
           messagebox.showinfo("Lenovo V_15", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def l_spec8():
           messagebox.showinfo("Lenovo IdeaPad 5", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def l_spec9():
           messagebox.showinfo("Lenovo V-13", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def l_spec10():
           messagebox.showinfo("Lenovo Gaming-3", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def l_spec11():
           messagebox.showinfo("Lenovo LOQ", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def l_spec12():
           messagebox.showinfo("Lenovo S-145", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def l_spec13():
           messagebox.showinfo("Lenovo E-15", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def l_spec14():
           messagebox.showinfo("Lenovo Slim-3", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def l_spec15():
           messagebox.showinfo("Lenovo E-17", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def l_spec16():
           messagebox.showinfo("Lenovo V-17", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro") 
        def l_spec17():
           messagebox.showinfo("Lenovo V-18", "Hard Disk: 1300 GB\nProcessor: 11th Gen Intel(R) Core(TM) i7-1165G7 @ 2.80GHz\nRam: 16.00GB\nWindows: Windows 11 Pro")                                    
        d_specifications1  = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",justify="center",command=d_spec1)
        d_specifications1.place(x=225, y=40)
        d_specifications2  = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec2)
        d_specifications2.place(x=225, y=70)
        d_specifications3  = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec3)
        d_specifications3.place(x=225, y=100)
        d_specifications4  = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec4)
        d_specifications4.place(x=225, y=130)
        d_specifications5  = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec5)
        d_specifications5.place(x=225, y=160)
        d_specifications6  = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec6)
        d_specifications6.place(x=225, y=190)
        d_specifications7  = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec7)
        d_specifications7.place(x=225, y=223)
        d_specifications8  = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec8)
        d_specifications8.place(x=225, y=255)
        d_specifications9  = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec9)
        d_specifications9.place(x=225, y=285)
        d_specifications10 = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec10)
        d_specifications10.place(x=225, y=315)
        d_specifications11 = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec11)
        d_specifications11.place(x=225, y=345)
        d_specifications12 = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec12)
        d_specifications12.place(x=225, y=375)
        d_specifications13 = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec13)
        d_specifications13.place(x=225, y=405)
        d_specifications14 = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec14)
        d_specifications14.place(x=225, y=435)
        d_specifications15 = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec15)
        d_specifications15.place(x=225, y=465)
        d_specifications16 = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec16)
        d_specifications16.place(x=225, y=495)
        d_specifications17 = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec17)
        d_specifications17.place(x=225, y=525)
        d_specifications18 = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec18)
        d_specifications18.place(x=225, y=555)
        d_specifications19 = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec19)
        d_specifications19.place(x=225, y=585)
        d_specifications20 = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec20)
        d_specifications20.place(x=225, y=615)
        d_specifications21 = Button(FF1, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=d_spec21)
        d_specifications21.place(x=225, y=646)        
        h_specifications1  = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec1)
        h_specifications1.place(x=225, y=40)
        h_specifications2  = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec2)
        h_specifications2.place(x=225, y=70)
        h_specifications3  = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec3)
        h_specifications3.place(x=225, y=100)
        h_specifications4  = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec4)
        h_specifications4.place(x=225, y=130)
        h_specifications5  = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec5)
        h_specifications5.place(x=225, y=160)
        h_specifications6  = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec6)
        h_specifications6.place(x=225, y=190)
        h_specifications7  = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec7)
        h_specifications7.place(x=225, y=223)
        h_specifications8  = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec8)
        h_specifications8.place(x=225, y=255)
        h_specifications9  = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec9)
        h_specifications9.place(x=225, y=285)
        h_specifications10 = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec10)
        h_specifications10.place(x=225, y=315)
        h_specifications11 = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec11)
        h_specifications11.place(x=225, y=345)
        h_specifications12 = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec12)
        h_specifications12.place(x=225, y=375)
        h_specifications13 = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec13)
        h_specifications13.place(x=225, y=405)
        h_specifications14 = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec14)
        h_specifications14.place(x=225, y=435)
        h_specifications15 = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec15)
        h_specifications15.place(x=225, y=465)
        h_specifications16 = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec16)
        h_specifications16.place(x=225, y=495)
        h_specifications17 = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec17)
        h_specifications17.place(x=225, y=525)
        h_specifications18 = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec18)
        h_specifications18.place(x=225, y=555)
        h_specifications19 = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec19)
        h_specifications19.place(x=225, y=585)
        h_specifications20 = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec20)
        h_specifications20.place(x=225, y=615)
        h_specifications21 = Button(FF2, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=h_spec21)
        h_specifications21.place(x=225, y=646)                      
        l_specifications1  = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec1)
        l_specifications1.place(x=225, y=40)
        l_specifications2  = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec2)
        l_specifications2.place(x=225, y=70)
        l_specifications3  = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec3)
        l_specifications3.place(x=225, y=100)
        l_specifications4  = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec4)
        l_specifications4.place(x=225, y=130)
        l_specifications5  = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec5)
        l_specifications5.place(x=225, y=160)
        l_specifications6  = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec6)
        l_specifications6.place(x=225, y=190)
        l_specifications7  = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec7)
        l_specifications7.place(x=225, y=223)
        l_specifications8  = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec8)
        l_specifications8.place(x=225, y=255)
        l_specifications9  = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec9)
        l_specifications9.place(x=225, y=285)
        l_specifications10 = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec10)
        l_specifications10.place(x=225, y=315)
        l_specifications11 = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec11)
        l_specifications11.place(x=225, y=345)
        l_specifications12 = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec12)
        l_specifications12.place(x=225, y=375)
        l_specifications13 = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec13)
        l_specifications13.place(x=225, y=405)
        l_specifications14 = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec14)
        l_specifications14.place(x=225, y=435)
        l_specifications15 = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec15)
        l_specifications15.place(x=225, y=465)
        l_specifications16 = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec16)
        l_specifications16.place(x=225, y=495)
        l_specifications17 = Button(FF3, text="specifications", font=("tajawal", 10), width=10, height=1, bg="#9E9E9E",command=l_spec17)
        l_specifications17.place(x=225, y=525)
        #==========================Entry=======================
        #========================Dell(Entry)====================
        Dell_Ent1 = Entry(FF1, width=4, textvariable=self.dell1, bd=3, justify=CENTER)
        Dell_Ent1.place(x=140, y=44)
        Dell_Ent2 = Entry(FF1, width=4,textvariable=self.dell2, bd=3, justify=CENTER)
        Dell_Ent2.place(x=140, y=75)
        Dell_Ent3 = Entry(FF1, width=4,textvariable=self.dell3, bd=3, justify=CENTER)
        Dell_Ent3.place(x=140, y=105)
        Dell_Ent4 = Entry(FF1, width=4,textvariable=self.dell4, bd=3, justify=CENTER)
        Dell_Ent4.place(x=140, y=135)
        Dell_Ent5 = Entry(FF1, width=4,textvariable=self.dell5, bd=3, justify=CENTER)
        Dell_Ent5.place(x=140, y=165)
        Dell_Ent6 = Entry(FF1, width=4,textvariable=self.dell6, bd=3, justify=CENTER)
        Dell_Ent6.place(x=140, y=195)
        Dell_Ent7 = Entry(FF1, width=4,textvariable=self.dell7, bd=3, justify=CENTER)
        Dell_Ent7.place(x=140, y=227)
        Dell_Ent8 = Entry(FF1, width=4,textvariable=self.dell8, bd=3, justify=CENTER)
        Dell_Ent8.place(x=140, y=259)
        Dell_Ent9 = Entry(FF1, width=4,textvariable=self.dell9, bd=3, justify=CENTER)
        Dell_Ent9.place(x=140, y=289)
        Dell_Ent10 = Entry(FF1, width=4,textvariable=self.dell10, bd=3, justify=CENTER)
        Dell_Ent10.place(x=140, y=319)
        Dell_Ent11 = Entry(FF1, width=4,textvariable=self.dell11, bd=3, justify=CENTER)
        Dell_Ent11.place(x=140, y=351)
        Dell_Ent12 = Entry(FF1, width=4,textvariable=self.dell12, bd=3, justify=CENTER)
        Dell_Ent12.place(x=140, y=381)
        Dell_Ent13 = Entry(FF1, width=4,textvariable=self.dell13, bd=3, justify=CENTER)
        Dell_Ent13.place(x=140, y=410)
        Dell_Ent14 = Entry(FF1, width=4,textvariable=self.dell14, bd=3, justify=CENTER)
        Dell_Ent14.place(x=140, y=440)
        Dell_Ent15 = Entry(FF1, width=4,textvariable=self.dell15, bd=3, justify=CENTER)
        Dell_Ent15.place(x=140, y=470)
        Dell_Ent16 = Entry(FF1, width=4,textvariable=self.dell16, bd=3, justify=CENTER)
        Dell_Ent16.place(x=140, y=500)
        Dell_Ent17 = Entry(FF1, width=4,textvariable=self.dell17, bd=3, justify=CENTER)
        Dell_Ent17.place(x=140, y=530)
        Dell_Ent18 = Entry(FF1, width=4,textvariable=self.dell18, bd=3, justify=CENTER)
        Dell_Ent18.place(x=140, y=560)
        Dell_Ent19 = Entry(FF1, width=4,textvariable=self.dell19, bd=3, justify=CENTER)
        Dell_Ent19.place(x=140, y=590)
        Dell_Ent20 = Entry(FF1, width=4,textvariable=self.dell20, bd=3, justify=CENTER)
        Dell_Ent20.place(x=140, y=620)
        Dell_Ent21 = Entry(FF1, width=4,textvariable=self.dell21, bd=3, justify=CENTER)
        Dell_Ent21.place(x=140, y=650)
        #====================hp[Entry]======================
        hp_Ent1 = Entry(FF2, width=4, textvariable=self.hp1, bd=3, justify=CENTER)
        hp_Ent1.place(x=140, y=45)
        hp_Ent2 = Entry(FF2, width=4, textvariable=self.hp2, bd=3, justify=CENTER)
        hp_Ent2.place(x=140, y=75)
        hp_Ent3 = Entry(FF2, width=4, textvariable=self.hp3, bd=3, justify=CENTER)
        hp_Ent3.place(x=140, y=105)
        hp_Ent4 = Entry(FF2, width=4, textvariable=self.hp4, bd=3, justify=CENTER)
        hp_Ent4.place(x=140, y=135)
        hp_Ent5 = Entry(FF2, width=4, textvariable=self.hp5, bd=3, justify=CENTER)
        hp_Ent5.place(x=140, y=165)
        hp_Ent6 = Entry(FF2, width=4, textvariable=self.hp6, bd=3, justify=CENTER)
        hp_Ent6.place(x=140, y=195)
        hp_Ent7 = Entry(FF2, width=4, textvariable=self.hp7, bd=3, justify=CENTER)
        hp_Ent7.place(x=140, y=227)
        hp_Ent8 = Entry(FF2, width=4, textvariable=self.hp8, bd=3, justify=CENTER)
        hp_Ent8.place(x=140, y=259)
        hp_Ent9 = Entry(FF2, width=4, textvariable=self.hp9, bd=3, justify=CENTER)
        hp_Ent9.place(x=140, y=289)
        hp_Ent10 = Entry(FF2, width=4, textvariable=self.hp10, bd=3, justify=CENTER)
        hp_Ent10.place(x=140, y=319)
        hp_Ent11 = Entry(FF2, width=4, textvariable=self.hp11, bd=3, justify=CENTER)
        hp_Ent11.place(x=140, y=351)
        hp_Ent12 = Entry(FF2, width=4, textvariable=self.hp12, bd=3, justify=CENTER)
        hp_Ent12.place(x=140, y=381)
        hp_Ent13 = Entry(FF2, width=4, textvariable=self.hp13, bd=3, justify=CENTER)
        hp_Ent13.place(x=140, y=410)
        hp_Ent14 = Entry(FF2, width=4, textvariable=self.hp14, bd=3, justify=CENTER)
        hp_Ent14.place(x=140, y=440)
        hp_Ent15 = Entry(FF2, width=4, textvariable=self.hp15, bd=3, justify=CENTER)
        hp_Ent15.place(x=140, y=470)
        hp_Ent16 = Entry(FF2, width=4, textvariable=self.hp16, bd=3, justify=CENTER)
        hp_Ent16.place(x=140, y=500)
        hp_Ent17 = Entry(FF2, width=4, textvariable=self.hp17, bd=3, justify=CENTER)
        hp_Ent17.place(x=140, y=530)
        hp_Ent18 = Entry(FF2, width=4, textvariable=self.hp18, bd=3, justify=CENTER)
        hp_Ent18.place(x=140, y=560)
        hp_Ent19 = Entry(FF2, width=4, textvariable=self.hp19, bd=3, justify=CENTER)
        hp_Ent19.place(x=140, y=590)
        hp_Ent20 = Entry(FF2, width=4, textvariable=self.hp20, bd=3, justify=CENTER)
        hp_Ent20.place(x=140, y=620)
        hp_Ent21 = Entry(FF2, width=4, textvariable=self.hp21, bd=3, justify=CENTER)
        hp_Ent21.place(x=140, y=650)
        #===================Lenovo[Entry]==========================
        lenovo_Ent1 = Entry(FF3, width=4, textvariable=self.Lenovo1, bd=3, justify=CENTER)
        lenovo_Ent1.place(x=140, y=45)
        lenovo_Ent2 = Entry(FF3, width=4, textvariable=self.Lenovo2, bd=3, justify=CENTER)
        lenovo_Ent2.place(x=140, y=75)
        lenovo_Ent3 = Entry(FF3, width=4, textvariable=self.Lenovo3, bd=3, justify=CENTER)
        lenovo_Ent3.place(x=140, y=105)
        lenovo_Ent4 = Entry(FF3, width=4, textvariable=self.Lenovo4, bd=3, justify=CENTER)
        lenovo_Ent4.place(x=140, y=135)
        lenovo_Ent5 = Entry(FF3, width=4, textvariable=self.Lenovo5, bd=3, justify=CENTER)
        lenovo_Ent5.place(x=140, y=165)
        lenovo_Ent6 = Entry(FF3, width=4, textvariable=self.Lenovo6, bd=3, justify=CENTER)
        lenovo_Ent6.place(x=140, y=195)
        lenovo_Ent7 = Entry(FF3, width=4, textvariable=self.Lenovo7, bd=3, justify=CENTER)
        lenovo_Ent7.place(x=140, y=227)
        lenovo_Ent8 = Entry(FF3, width=4, textvariable=self.Lenovo8, bd=3, justify=CENTER)
        lenovo_Ent8.place(x=140, y=259)
        lenovo_Ent9 = Entry(FF3, width=4, textvariable=self.Lenovo9, bd=3, justify=CENTER)
        lenovo_Ent9.place(x=140, y=289)
        lenovo_Ent10 = Entry(FF3, width=4, textvariable=self.Lenovo10, bd=3, justify=CENTER)
        lenovo_Ent10.place(x=140, y=319)
        lenovo_Ent11 = Entry(FF3, width=4, textvariable=self.Lenovo11, bd=3, justify=CENTER)
        lenovo_Ent11.place(x=140, y=351)
        lenovo_Ent12 = Entry(FF3, width=4, textvariable=self.Lenovo12, bd=3, justify=CENTER)
        lenovo_Ent12.place(x=140, y=381)
        lenovo_Ent13 = Entry(FF3, width=4, textvariable=self.Lenovo13, bd=3, justify=CENTER)
        lenovo_Ent13.place(x=140, y=410)
        lenovo_Ent14 = Entry(FF3, width=4, textvariable=self.Lenovo14, bd=3, justify=CENTER)
        lenovo_Ent14.place(x=140, y=440)
        lenovo_Ent15 = Entry(FF3, width=4, textvariable=self.Lenovo15, bd=3, justify=CENTER)
        lenovo_Ent15.place(x=140, y=470)
        lenovo_Ent16 = Entry(FF3, width=4, textvariable=self.Lenovo16, bd=3, justify=CENTER)
        lenovo_Ent16.place(x=140, y=500)
        lenovo_Ent17 = Entry(FF3, width=4, textvariable=self.Lenovo17, bd=3, justify=CENTER)
        lenovo_Ent17.place(x=140, y=530)  
        #==============Welcome==================   
        self.welcome()
    def welcome(self): 
      self.textarea.delete("1.0", END)
      self.textarea.insert(END,"       Welcome to Our Laptop Shop")
      self.textarea.insert(END, "\n====================================")
      self.textarea.insert(END, f"\n\t B.NUM   : {self.bill_user.get () } ")
      self.textarea.insert(END, f"\n\t NAME    : {self.name_user.get () } ")
      self.textarea.insert(END, f"\n\t PHONE   : {self.phone_user.get() } ")
      self.textarea.insert(END, "\n====================================")
      self.textarea.insert(END, "\nPrice\t     Quantity\t     Purchases")
      self.textarea.insert(END, "\n====================================") 
      self.create_bill 
      #============Total===============                       
    def total(self) :
        self.d1= self.dell1.get()*23000 
        self.d2= self.dell2.get()*27000 
        self.d3= self.dell3.get()*34000 
        self.d4= self.dell4.get()*47000 
        self.d5= self.dell5.get()*38750 
        self.d6= self.dell6.get()*35999 
        self.d7= self.dell7.get()*41186 
        self.d8= self.dell8.get()*44400 
        self.d9= self.dell9.get()*23000 
        self.d10= self.dell10.get()*20309 
        self.d11= self.dell11.get()*17000 
        self.d12= self.dell12.get()*25000 
        self.d13= self.dell13.get()*43500 
        self.d14= self.dell14.get()*18000 
        self.d15= self.dell15.get()*29000 
        self.d16= self.dell16.get()*30000 
        self.d17= self.dell17.get()*28004
        self.d18= self.dell18.get()*19700 
        self.d19= self.dell19.get()*26000 
        self.d20= self.dell20.get()*36000 
        self.d21= self.dell21.get()*50000    
        self.totall=float (                                  
          self.d1 + self.d2 + self.d3 + self.d4 + self.d5 + self.d6 + self.d7 + self.d8 + self.d9 + self.d10 + self.d11 + self.d12 + self.d13 + self.d14 + self.d15 + self.d16 + self.d17 + self.d18 + self.d19 + self.d20 + self.d21
         )
        self.dell.set(str(self.totall)+" L.E ")

        self.h1= self.hp1.get()*23000 
        self.h2= self.hp2.get()*27000 
        self.h3= self.hp3.get()*34000 
        self.h4= self.hp4.get()*47000 
        self.h5= self.hp5.get()*38750 
        self.h6= self.hp6.get()*35999 
        self.h7= self.hp7.get()*41186 
        self.h8= self.hp8.get()*44400 
        self.h9= self.hp9.get()*23000 
        self.h10= self.hp10.get()*20309 
        self.h11= self.hp11.get()*17000 
        self.h12= self.hp12.get()*25000 
        self.h13= self.hp13.get()*43500 
        self.h14= self.hp14.get()*18000 
        self.h15= self.hp15.get()*29000 
        self.h16= self.hp16.get()*30000 
        self.h17= self.hp17.get()*28004
        self.h18= self.hp18.get()*19700 
        self.h19= self.hp19.get()*26000 
        self.h20= self.hp20.get()*36000 
        self.h21= self.hp21.get()*50000    
        self.totall2=float (                                  
           self.h1 + self.h2 + self.h3 + self.h4 + self.h5 + self.h6 + self.h7 + self.h8 + self.h9 + self.h10 + self.h11 + self.h12 + self.h13 + self.h14 + self.h15 + self.h16 + self.h17 + self.h18 + self.h19 + self.h20 + self.h21
         )
        self.hp.set(str(self.totall2)+" L.E ")
        self.l1= self.Lenovo1.get()*23000 
        self.l2= self.Lenovo2.get()*27000 
        self.l3= self.Lenovo3.get()*34000 
        self.l4= self.Lenovo4.get()*47000 
        self.l5= self.Lenovo5.get()*38750 
        self.l6= self.Lenovo6.get()*35999 
        self.l7= self.Lenovo7.get()*41186 
        self.l8= self.Lenovo8.get()*44400 
        self.l9= self.Lenovo9.get()*23000 
        self.l10= self.Lenovo10.get()*20309 
        self.l11= self.Lenovo11.get()*17000 
        self.l12= self.Lenovo12.get()*25000 
        self.l13= self.Lenovo13.get()*43500 
        self.l14= self.Lenovo14.get()*18000 
        self.l15= self.Lenovo15.get()*29000 
        self.l16= self.Lenovo16.get()*30000 
        self.l17= self.Lenovo17.get()*28004

        self.totall3=float (                                  
           self.l1 + self.l2 + self.l3 + self.l4 + self.l5 + self.l6 + self.l7 + self.l8 + self.l9 + self.l10 + self.l11 + self.l12 + self.l13 + self.l14 + self.l15 + self.l16 + self.l17
         )
        self.lenovo.set(str(self.totall3)+" L.E ")
        self.all=float(self.totall + self.totall2 + self.totall3)
    def clear(self) :    
       self.dell1.set(0)    
       self.dell2.set(0)
       self.dell3.set(0)
       self.dell4.set(0)
       self.dell5.set(0)
       self.dell6.set(0)
       self.dell7.set(0)
       self.dell8.set(0)
       self.dell9.set(0)
       self.dell10.set(0)
       self.dell11.set(0)
       self.dell12.set(0)
       self.dell13.set(0)
       self.dell14.set(0)
       self.dell15.set(0)
       self.dell16.set(0)
       self.dell17.set(0)
       self.dell18.set(0)
       self.dell19.set(0)
       self.dell20.set(0)
       self.dell21.set(0)
       self.hp1.set(0)    
       self.hp2.set(0)
       self.hp3.set(0)
       self.hp4.set(0)
       self.hp5.set(0)
       self.hp6.set(0)
       self.hp7.set(0)
       self.hp8.set(0)
       self.hp9.set(0)
       self.hp10.set(0)
       self.hp11.set(0)
       self.hp12.set(0)
       self.hp13.set(0)
       self.hp14.set(0)
       self.hp15.set(0)
       self.hp16.set(0)
       self.hp17.set(0)
       self.hp18.set(0)
       self.hp19.set(0)
       self.hp20.set(0)
       self.hp21.set(0)
       self.Lenovo1.set(0)    
       self.Lenovo2.set(0)
       self.Lenovo3.set(0)
       self.Lenovo4.set(0)
       self.Lenovo5.set(0)
       self.Lenovo6.set(0)
       self.Lenovo7.set(0)
       self.Lenovo8.set(0)
       self.Lenovo9.set(0)
       self.Lenovo10.set(0)
       self.Lenovo11.set(0)
       self.Lenovo12.set(0)
       self.Lenovo13.set(0)
       self.Lenovo14.set(0)
       self.Lenovo15.set(0)
       self.Lenovo16.set(0)
       self.Lenovo17.set(0)
       self.dell.set(0)
       self.hp.set(0)
       self.lenovo.set(0)
       self.name_user.set("")
       self.phone_user.set("")
       self.bill_user.set("")
    def savee(self) :
       op = messagebox.askyesno("Save","Do You Want To Save This Bill ? ")    
       if op > 0 :
           self.new_bill = self.textarea.get("1.0", END)
           f1 = open("D:\\buy\\"+str(self.bill_user.get())+".txt","W", encoding="utf-8")
           f1.write=(self.new_bill)
           f1.close()
       else :
          return   
    def create_bill(self) :
       if self.name_user.get() == "" or self.phone_user.get() == "":
        messagebox.showerror("Error", "The name and phone number field may not be left empty")   
       elif self.dell.get() == "0.0 L.E" and self.hp.get() == "0.0 L.E" and self.lenovo.get() == "0.0 L.E" :
        messagebox.showerror("Error", "No any specified purchases\n please choose one purchase at least!")
       else:
          self.welcome()
          if self.dell1.get() !=0:
             self.textarea.insert(END,f"\n {self.d1}\t\t{self.dell1.get()}\t\t Dell Vostro 3510 ") 
          if self.dell2.get() !=0:
             self.textarea.insert(END,f"\n {self.d2}\t\t{self.dell2.get()}\t\t Dell Latitude5430 ")   
          if self.dell3.get() !=0:
             self.textarea.insert(END,f"\n {self.d3}\t\t{self.dell3.get()}\t\t Dell Inspiron5511 ") 
          if self.dell4.get() !=0:
             self.textarea.insert(END,f"\n {self.d4}\t\t{self.dell4.get()}\t\t Dell G15-5511 ")  
          if self.dell5.get() !=0:
             self.textarea.insert(END,f"\n {self.d5}\t\t{self.dell5.get()}\t\t Dell Inspiron 5406 ") 
          if self.dell6.get() !=0:
             self.textarea.insert(END,f"\n {self.d6}\t\t{self.dell6.get()}\t\t Dell Vostro 3500 ")                       
          if self.dell7.get() !=0:
             self.textarea.insert(END,f"\n {self.d7}\t\t{self.dell7.get()}\t\t Dell All in one ") 
          if self.dell8.get() !=0:
             self.textarea.insert(END,f"\n {self.d8}\t\t{self.dell8.get()}\t\t Dell Note Book ") 
          if self.dell9.get() !=0:
             self.textarea.insert(END,f"\n {self.d9}\t\t{self.dell9.get()}\t\t Xps 13 plus ") 
          if self.dell10.get() !=0:
             self.textarea.insert(END,f"\n {self.d10}\t\t{self.dell10.get()}\t\t inspiron 13 ") 
          if self.dell11.get() !=0:
             self.textarea.insert(END,f"\n {self.d11}\t\t{self.dell11.get()}\t\t Dell G15 3600 ") 
          if self.dell12.get() !=0:
             self.textarea.insert(END,f"\n {self.d12}\t\t{self.dell12.get()}\t\t Dell Latitude 7330 ") 
          if self.dell13.get() !=0:
             self.textarea.insert(END,f"\n {self.d13}\t\t{self.dell13.get()}\t\t Dell Inspiron 12 ") 
          if self.dell14.get() !=0:
             self.textarea.insert(END,f"\n {self.d14}\t\t{self.dell14.get()}\t\t Dell Latitude 3510 ") 
          if self.dell15.get() !=0:
             self.textarea.insert(END,f"\n {self.d15}\t\t{self.dell15.get()}\t\t Dell G15 3510 ") 
          if self.dell16.get() !=0:
             self.textarea.insert(END,f"\n {self.d16}\t\t{self.dell16.get()}\t\t Dell G15 3720 ") 
          if self.dell17.get() !=0:
             self.textarea.insert(END,f"\n {self.d17}\t\t{self.dell17.get()}\t\t Dell 5510 3510 ") 
          if self.dell18.get() !=0:
             self.textarea.insert(END,f"\n {self.d18}\t\t{self.dell18.get()}\t\t Dell Vostro 3520 ") 
          if self.dell19.get() !=0:
             self.textarea.insert(END,f"\n {self.d19}\t\t{self.dell19.get()}\t\t Dell Inspiron 3406 ") 
          if self.dell20.get() !=0:
             self.textarea.insert(END,f"\n {self.d20}\t\t{self.dell20.get()}\t\t Dell Vostro 3401 ") 
          if self.dell21.get() !=0:
             self.textarea.insert(END,f"\n {self.d21}\t\t{self.dell21.get()}\t\t Dell Inspiron 5420 ") 
             
          if self.hp1.get() !=0:
             self.textarea.insert(END,f"\n {self.h1}\t\t{self.hp1.get()}\t\t HP probook 450") 
          if self.hp2.get() !=0:
             self.textarea.insert(END,f"\n {self.h2}\t\t{self.hp2.get()}\t\t HP 15s")   
          if self.hp3.get() !=0:
             self.textarea.insert(END,f"\n {self.h3}\t\t{self.hp3.get()}\t\t HP Pavilion") 
          if self.hp4.get() !=0:
             self.textarea.insert(END,f"\n {self.h4}\t\t{self.hp4.get()}\t\t HP Victus 16")  
          if self.hp5.get() !=0:
             self.textarea.insert(END,f"\n {self.h5}\t\t{self.hp5.get()}\t\t HP Victus 15") 
          if self.hp6.get() !=0:
             self.textarea.insert(END,f"\n {self.h6}\t\t{self.hp6.get()}\t\t HP ZBook G6")                       
          if self.hp7.get() !=0:
             self.textarea.insert(END,f"\n {self.h7}\t\t{self.hp7.get()}\t\t HP ZBook G3") 
          if self.hp8.get() !=0:
             self.textarea.insert(END,f"\n {self.h8}\t\t{self.hp8.get()}\t\t HP ZBook 15") 
          if self.hp9.get() !=0:
             self.textarea.insert(END,f"\n {self.h9}\t\t{self.hp9.get()}\t\t HP envy x360") 
          if self.hp10.get() !=0:
             self.textarea.insert(END,f"\n {self.h10}\t\t{self.hp10.get()}\t\t HP Spectre x365") 
          if self.hp11.get() !=0:
             self.textarea.insert(END,f"\n {self.h11}\t\t{self.hp11.get()}\t\t HP Elite Book") 
          if self.hp12.get() !=0:
             self.textarea.insert(END,f"\n {self.h12}\t\t{self.hp12.get()}\t\t HP Probook 450") 
          if self.hp13.get() !=0:
             self.textarea.insert(END,f"\n {self.h13}\t\t{self.hp13.get()}\t\t HP Victus15 AMD") 
          if self.hp14.get() !=0:
             self.textarea.insert(END,f"\n {self.h14}\t\t{self.hp14.get()}\t\t HP victus 15 eq") 
          if self.hp15.get() !=0:
             self.textarea.insert(END,f"\n {self.h15}\t\t{self.hp15.get()}\t\t HP Victus13s") 
          if self.hp16.get() !=0:
             self.textarea.insert(END,f"\n {self.h16}\t\t{self.hp16.get()}\t\t HP Victus12") 
          if self.hp17.get() !=0:
             self.textarea.insert(END,f"\n {self.h17}\t\t{self.hp17.get()}\t\t HP Elite Book2") 
          if self.hp18.get() !=0:
             self.textarea.insert(END,f"\n {self.h18}\t\t{self.hp18.get()}\t\t HP ZBOOK G5") 
          if self.hp19.get() !=0:
             self.textarea.insert(END,f"\n {self.h19}\t\t{self.hp19.get()}\t\t HP ZBOOK") 
          if self.hp20.get() !=0:
             self.textarea.insert(END,f"\n {self.h20}\t\t{self.hp20.get()}\t\t HP Pavalion") 
          if self.hp21.get() !=0:
             self.textarea.insert(END,f"\n {self.h21}\t\t{self.hp21.get()}\t\t HP Pavailion 2*z")    
             
          if self.Lenovo1.get() !=0:
             self.textarea.insert(END,f"\n {self.l1}\t\t{self.Lenovo1.get()}\t\t Lenovo IdeaPad") 
          if self.Lenovo2.get() !=0:
             self.textarea.insert(END,f"\n {self.l2}\t\t{self.Lenovo2.get()}\t\t Lenovo Legion 5")   
          if self.Lenovo3.get() !=0:
             self.textarea.insert(END,f"\n {self.l3}\t\t{self.Lenovo3.get()}\t\t Lenovo Flex") 
          if self.Lenovo4.get() !=0:
             self.textarea.insert(END,f"\n {self.l4}\t\t{self.Lenovo4.get()}\t\t Lenovo IdeaPad A")  
          if self.Lenovo5.get() !=0:
             self.textarea.insert(END,f"\n {self.l5}\t\t{self.Lenovo5.get()}\t\t Lenovo thinkBook") 
          if self.Lenovo6.get() !=0:
             self.textarea.insert(END,f"\n {self.l6}\t\t{self.Lenovo6.get()}\t\t Lenovo L13")                       
          if self.Lenovo7.get() !=0:
             self.textarea.insert(END,f"\n {self.l7}\t\t{self.Lenovo7.get()}\t\t Lenovo V_15") 
          if self.Lenovo8.get() !=0:
             self.textarea.insert(END,f"\n {self.l8}\t\t{self.Lenovo8.get()}\t\t Lenovo IdeaPad 5") 
          if self.Lenovo9.get() !=0:
             self.textarea.insert(END,f"\n {self.l9}\t\t{self.Lenovo9.get()}\t\t Lenovo V-13") 
          if self.Lenovo10.get() !=0:
             self.textarea.insert(END,f"\n {self.l10}\t\t{self.Lenovo10.get()}\t\t Lenovo Gaming-3") 
          if self.Lenovo11.get() !=0:
             self.textarea.insert(END,f"\n {self.l11}\t\t{self.Lenovo11.get()}\t\t Lenovo LOQ") 
          if self.Lenovo12.get() !=0:
             self.textarea.insert(END,f"\n {self.l12}\t\t{self.Lenovo12.get()}\t\t Lenovo S-145") 
          if self.Lenovo13.get() !=0:
             self.textarea.insert(END,f"\n {self.l13}\t\t{self.Lenovo13.get()}\t\t Lenovo E-15") 
          if self.Lenovo14.get() !=0:
             self.textarea.insert(END,f"\n {self.l14}\t\t{self.Lenovo14.get()}\t\t Lenovo Slim-3") 
          if self.Lenovo15.get() !=0:
             self.textarea.insert(END,f"\n {self.l15}\t\t{self.Lenovo15.get()}\t\t Lenovo E-17") 
          if self.Lenovo16.get() !=0:
             self.textarea.insert(END,f"\n {self.l16}\t\t{self.Lenovo16.get()}\t\t Lenovo V-17") 
          if self.Lenovo17.get() !=0:
             self.textarea.insert(END,f"\n {self.l17}\t\t{self.Lenovo17.get()}\t\t Lenovo V-18") 
          self.textarea.insert(END ,"\n.....................................\n")   
          self.textarea.insert(END,F"\n\t TOTAL =  {self.all} L.E")  
          self.textarea.insert(END ,"\n.....................................\n")  
          self.savee()
root= Tk()
ob = Shop(root)
root.mainloop()        
