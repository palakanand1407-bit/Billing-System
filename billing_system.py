import tkinter
from tkinter import*
import time
import datetime
import math,random
from tkinter import messagebox
import os
 
localtime=time.asctime(time.localtime(time.time()))
 
 
class Bill_App:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1350x700+0+0")
        self.root.title(" Billing Point")
        bg_color="#6D1772"
        title=Label(self.root,text="Billing point",bd=12,relief=GROOVE,
                    bg='#b2bec3',fg="#2d3436",font=('arial',30,'bold'),pady=1).pack(fill=X)
        #========================================================================================================
        #                             VARIABLES
        #========================================================================================================
        
        #======LADIES WEAR===============
        self.saree=IntVar()
        self.l_shirt=IntVar()
        self.gown=IntVar()
        self.jeans=IntVar()
        self.salwar_suit=IntVar()
        self.kurties=IntVar()
        #======GENTS WEAR=================
        self.kurta_set=IntVar()
        self.g_shirt=IntVar()
        self.trousers=IntVar()
        self.shorts=IntVar()
        self.joggers=IntVar()
        self.denim=IntVar()
        #======KIDS WEAR================
        self.frocks=IntVar()
        self.playsuit=IntVar()
        self.hoodies=IntVar()
        self.suit=IntVar()
        self.t_shirts=IntVar()
        self.night_wear=IntVar()
        #======total tax price===========
        self.ladies_wear_price=StringVar()
        self.gents_wear_price=StringVar()
        self.kids_wear_price=StringVar()
        
        self.ladies_wear_tax=StringVar()
        self.gents_wear_tax=StringVar()
        self.kids_wear_tax=StringVar()
        
        #======customer================
        self.c_name=StringVar()
        self.c_phone=StringVar()
        
        self.bill_no=StringVar()
        x=random.randint(10000,99999)
        self.bill_no.set(str(x))
        self.search_bill=StringVar()
        #======customer================
        
        time=Label(root,font=('arial 15 bold'),text=localtime,fg='gold',bg=bg_color).pack(fill=X)
 
        #========================================================================================================
        #                             CUSTOMER DETAIL FRAME
        #========================================================================================================
 
        F1=LabelFrame(self.root,text="CUSTOMER DETAILS",bd=12,relief=GROOVE,font=('arial',15,'bold'),fg='gold',bg=bg_color)
        F1.place(x=0,y=80,relwidth=1)
            
        cname_lbl=Label(F1,text="Customer Name",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=0,column=0,padx=20,pady=5)
        cname_txt=Entry(F1,width=13,textvariable=self.c_name,font='arial 15',bd=7,relief=SUNKEN).grid(row=0,column=1,pady=5,padx=10)
 
        cphone_lbl=Label(F1,text="Customer Contact",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=0,column=2,padx=20,pady=5)
        cphone_txt=Entry(F1,width=13,textvariable=self.c_phone,font='arial 15',bd=3,relief=SUNKEN).grid(row=0,column=3,pady=5,padx=10)
 
        c_bill_lbl=Label(F1,text="Bill Number",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=0,column=4,padx=20,pady=5)
        c_bill_txt=Entry(F1,width=13,textvariable=self.search_bill,font='arial 15',bd=3,relief=SUNKEN).grid(row=0,column=5,pady=5,padx=10)
 
        bill_btn=Button(F1,command=self.find_bill,text="Search",width=6,bd=7,font=('arial', 18, 'bold'),padx=5)
        bill_btn.grid(row=0,column=6)
 
        #========================================================================================================
        #                             Ladies Frame
        #========================================================================================================
 
        F2=LabelFrame(self.root,text="LADIES WEAR",bd=12,relief=GROOVE,font=('arial',15,'bold'),fg='gold',bg=bg_color)
        F2.place(x=0,y=170,width=325,height=380)
 
        bath_lbl=Label(F2,text="Saree",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=0,column=0,padx=10,pady=10,sticky="w")
        bath_txt=Entry(F2,width=15,textvariable=self.saree,font='arial 15',bd=3,relief=SUNKEN).grid(row=0,column=1,pady=10,padx=10)
 
        Face_cream_lbl=Label(F2,text="L_Shirt",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=1,column=0,padx=10,pady=10,sticky="w")
        Face_cream_txt=Entry(F2,width=15,textvariable=self.l_shirt,font='arial 15',bd=3,relief=SUNKEN).grid(row=1,column=1,pady=10,padx=10)
 
        Face_w_lbl=Label(F2,text="Gown",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=2,column=0,padx=10,pady=10,sticky="w")
        Face_w_txt=Entry(F2,width=15,textvariable=self.gown,font='arial 15',bd=3,relief=SUNKEN).grid(row=2,column=1,pady=10,padx=10)
 
        Hair_s_lbl=Label(F2,text="Jeans",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=3,column=0,padx=10,pady=10,sticky="w")
        Hair_s_txt=Entry(F2,width=15,textvariable=self.jeans,font='arial 15',bd=3,relief=SUNKEN).grid(row=3,column=1,pady=10,padx=10)
 
        Hair_g_lbl=Label(F2,text="Salwar Suit",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=4,column=0,padx=10,pady=10,sticky="w")
        Hair_g_txt=Entry(F2,width=15,textvariable=self.salwar_suit,font='arial 15',bd=3,relief=SUNKEN).grid(row=4,column=1,pady=10,padx=10)
        
        Body_lbl=Label(F2,text="Kurties",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=5,column=0,padx=10,pady=10,sticky="w")
        Body_txt=Entry(F2,width=15,textvariable=self.kurties,font='arial 15',bd=3,relief=SUNKEN).grid(row=5,column=1,pady=10,padx=10)
 
        #========================================================================================================
        #                             GENTS FRAME
        #========================================================================================================
 
        F3=LabelFrame(self.root,text="GENTS WEAR",bd=12,relief=GROOVE,font=('arial',15,'bold'),fg='gold',bg=bg_color)
        F3.place(x=335,y=170,width=325,height=380)
 
        g1_lbl=Label(F3,text="Kurta Set",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=0,column=0,padx=10,pady=10,sticky="w")
        g1_txt=Entry(F3,width=15,textvariable=self.kurta_set,font='arial 15',bd=3,relief=SUNKEN).grid(row=0,column=1,pady=10,padx=10)
 
        g2_lbl=Label(F3,text="G_Shirt",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=1,column=0,padx=10,pady=10,sticky="w")
        g2_txt=Entry(F3,width=15,textvariable=self.g_shirt,font='arial 15',bd=3,relief=SUNKEN).grid(row=1,column=1,pady=10,padx=10)
 
        g3_lbl=Label(F3,text="Trousers",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=2,column=0,padx=10,pady=10,sticky="w")
        g3_txt=Entry(F3,width=15,textvariable=self.trousers,font='arial 15',bd=3,relief=SUNKEN).grid(row=2,column=1,pady=10,padx=10)
 
        g4_lbl=Label(F3,text="Shorts",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=3,column=0,padx=10,pady=10,sticky="w")
        g4_txt=Entry(F3,width=15,textvariable=self.shorts,font='arial 15',bd=3,relief=SUNKEN).grid(row=3,column=1,pady=10,padx=10)
 
        g5_lbl=Label(F3,text="Joggers",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=4,column=0,padx=10,pady=10,sticky="w")
        g5_txt=Entry(F3,width=15,textvariable=self.joggers,font='arial 15',bd=3,relief=SUNKEN).grid(row=4,column=1,pady=10,padx=10)
        
        g6_lbl=Label(F3,text="Denim",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=5,column=0,padx=10,pady=10,sticky="w")
        g6_txt=Entry(F3,width=15,textvariable=self.denim,font='arial 15',bd=3,relief=SUNKEN).grid(row=5,column=1,pady=10,padx=10)
        #========================================================================================================
        #                             KIDS FRAME
        #========================================================================================================
 
        
        F4=LabelFrame(self.root,text="KIDS WEAR",bd=12,relief=GROOVE,font=('arial',15,'bold'),fg='gold',bg=bg_color)
        F4.place(x=635,y=170,width=325,height=380)
 
        c1_lbl=Label(F4,text="Frocks",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=0,column=0,padx=10,pady=10,sticky="w")
        c1_txt=Entry(F4,width=15,textvariable=self.frocks,font='arial 15',bd=3,relief=SUNKEN).grid(row=0,column=1,pady=10,padx=10)
 
        c2_lbl=Label(F4,text="PlaySuit",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=1,column=0,padx=10,pady=10,sticky="w")
        c2_txt=Entry(F4,width=15,textvariable=self.playsuit,font='arial 15',bd=3,relief=SUNKEN).grid(row=1,column=1,pady=10,padx=10)
 
        c3_lbl=Label(F4,text="Hoodies",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=2,column=0,padx=10,pady=10,sticky="w")
        c3_txt=Entry(F4,width=15,textvariable=self.hoodies,font='arial 15',bd=3,relief=SUNKEN).grid(row=2,column=1,pady=10,padx=10)
 
        c4_lbl=Label(F4,text="Suit",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=3,column=0,padx=10,pady=10,sticky="w")
        c4_txt=Entry(F4,width=15,textvariable=self.suit,font='arial 15',bd=3,relief=SUNKEN).grid(row=3,column=1,pady=10,padx=10)
 
        c5_lbl=Label(F4,text="T_Shirts",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=4,column=0,padx=10,pady=10,sticky="w")
        c5_txt=Entry(F4,width=15,textvariable=self.t_shirts,font='arial 15',bd=3,relief=SUNKEN).grid(row=4,column=1,pady=10,padx=10)
        
        c6_lbl=Label(F4,text="Night_Wear",bg=bg_color,fg='white',font=('arial',18,'bold')).grid(row=5,column=0,padx=10,pady=10,sticky="w")
        c6_txt=Entry(F4,width=15,textvariable=self.night_wear,font='arial 15',bd=3,relief=SUNKEN).grid(row=5,column=1,pady=10,padx=10)
 
        #========================================================================================================
        #                             BILL AREA
        #========================================================================================================
 
        F5=Frame(self.root,bd=12,relief=GROOVE)
        F5.place(x=935,y=174,width=435,height=340)
        bill_title=Label(F5,text='Bill Area',font=('arial 15 bold'),bd=7,relief=GROOVE).pack(fill=X)
        scrol_y=Scrollbar(F5,orient=VERTICAL)
        self.txtarea=Text(F5,yscrollcommand=scrol_y.set)
        scrol_y.pack(side=RIGHT,fill=Y)
        scrol_y.config(command=self.txtarea.yview)
        self.txtarea.pack(fill=BOTH,expand=1)      
        #========================================================================================================
        #                             BUTTON FRAME
        #========================================================================================================
 
        F6=LabelFrame(self.root,text="Bill Menu",bd=12,relief=GROOVE,font=('arial',15,'bold'),fg='gold',bg=bg_color)
        F6.place(x=0,y=510,relwidth=1,height=142)
        
        m1_lbl=Label(F6,text='Cost of Ladies Wear',bg=bg_color,fg="white",font=('arial',15,'bold')).grid(row=1,column=0,padx=5,pady=1,sticky="w")
        m1_txt=Entry(F6,width=18,textvariable=self.ladies_wear_price,font=('arial',10,'bold'),bd=5,relief=SUNKEN).grid(row=1,column=1,padx=10,pady=1)
 
        m2_lbl=Label(F6,text='Cost of Gents Wear',bg=bg_color,fg="white",font=('arial',15,'bold')).grid(row=2,column=0,padx=5,pady=1,sticky="w")
        m2_txt=Entry(F6,width=18,textvariable=self.gents_wear_price,font=('arial',10,'bold'),bd=5,relief=SUNKEN).grid(row=2,column=1,padx=10,pady=1)
 
        m3_lbl=Label(F6,text='Cost of Kids Wear',bg=bg_color,fg="white",font=('arial',15,'bold')).grid(row=3,column=0,padx=5,pady=1,sticky="w")
        m3_txt=Entry(F6,width=18,textvariable=self.kids_wear_price,font=('arial',10,'bold'),bd=5,relief=SUNKEN).grid(row=3,column=1,padx=10,pady=1)
 
        c1_lbl=Label(F6,text='Ladies Wear Tax',bg=bg_color,fg="white",font=('arial',15,'bold')).grid(row=1,column=2,padx=5,pady=1,sticky="w")
        c1_txt=Entry(F6,width=18,textvariable=self.ladies_wear_tax,font=('arial',10,'bold'),bd=5,relief=SUNKEN).grid(row=1,column=3,padx=10,pady=1)
 
        c2_lbl=Label(F6,text='Gents Wear Tax',bg=bg_color,fg="white",font=('arial',15,'bold')).grid(row=2,column=2,padx=5,pady=1,sticky="w")
        c2_txt=Entry(F6,width=18,textvariable=self.gents_wear_tax,font=('arial',10,'bold'),bd=5,relief=SUNKEN).grid(row=2,column=3,padx=10,pady=1)
 
        c3_lbl=Label(F6,text='Kids Wear Tax',bg=bg_color,fg="white",font=('arial',15,'bold')).grid(row=3,column=2,padx=5,pady=1,sticky="w")
        c3_txt=Entry(F6,width=18,textvariable=self.kids_wear_tax,font=('arial',10,'bold'),bd=5,relief=SUNKEN).grid(row=3,column=3,padx=10,pady=1)
 
 
 
        #m5_lbl=Label(F6,text='Total Amount',bg=bg_color,fg="white",font=('arial',15,'bold')).grid(row=2,column=4,padx=5,pady=1,sticky="w")
        #m5_txt=Entry(F6,width=18,textvariable=self.total_amount,font=('arial',10,'bold'),bd=5,relief=SUNKEN).grid(row=2,column=5,padx=10,pady=1)
 
 
        btn_F=Frame(F6,bd=7,relief=GROOVE)
        btn_F.place(x=820,y=15,width=470,height=80)
 
        total_btn=Button(btn_F,command=self.total,text='Total',bg=bg_color,fg="black",pady=15,width=11,font='arial 15 bold').grid(row=0,column=0,padx=5,pady=5)
        GBill_btn=Button(btn_F,text='Generate Bill',command=self.bill_area,bg="#b2bec3",fg="black",pady=15,width=11,font='arial 15 bold').grid(row=0,column=1,padx=5,pady=5)
        Clear_btn=Button(btn_F,command=self.clear_data,text='Clear',bg="#b2bec3",fg="black",pady=15,width=11,font='arial 15 bold').grid(row=0,column=2,padx=5,pady=5)
        Exit_btn=Button(btn_F,command=self.Exit_app,text='Exit',bg="#b2bec3",fg="black",pady=15,width=11,font='arial 15 bold').grid(row=0,column=3,padx=5,pady=5)
        self.welcome_bill()
 
        #========================================================================================================
        #                             PROGRAM
        #========================================================================================================
 
    def total(self):
        self.c_s_p=self.saree.get()*800
        self.c_fc_p=self.l_shirt.get()*600
        self.c_fw_p=self.gown.get()*2000
        self.c_hs_p=self.jeans.get()*800
        self.c_hg_p=self.salwar_suit.get()*900
        self.c_bl_p=self.kurties.get()*500
                     
        self.total_ladies_wear_price=float(
                                     self.c_s_p+
                                     self.c_fc_p+
                                     self.c_fw_p+
                                     self.c_hs_p+
                                     self.c_hg_p+
                                     self.c_bl_p
                                    )
        self.ladies_wear_price.set("Rs."+str(self.total_ladies_wear_price))
        self.c_tax=round((self.total_ladies_wear_price*0.05),2)
        self.ladies_wear_tax.set("Rs."+str(self.c_tax))
 
 
 
        self.g_r_p=self.kurta_set.get()*1200
        self.g_f_p=self.g_shirt.get()*800
        self.g_d_p=self.trousers.get()*1500
        self.g_w_p=self.shorts.get()*400
        self.g_s_p=self.joggers.get()*500
        self.g_t_p=self.denim.get()*1500
 
        self.total_gents_wear_price=float(
                                    self.g_r_p+
                                    self.g_f_p+
                                    self.g_d_p+
                                    self.g_w_p+
                                    self.g_s_p+
                                    self.g_t_p
                                    )
        self.gents_wear_price.set("Rs."+str(self.total_gents_wear_price))
        self.g_tax=round((self.total_gents_wear_price*0.01),2)
        self.gents_wear_tax.set("Rs."+str(self.g_tax))
 
 
 
        self.d_m_p=self.frocks.get()*800
        self.d_l_p=self.playsuit.get()*500
        self.d_f_p=self.hoodies.get()*750
        self.d_o_p=self.suit.get()*1100
        self.d_l_p=self.t_shirts.get()*500
        self.d_s_p=self.night_wear.get()*700
        
 
        self.total_kids_wear_price=float(
                                    self.d_m_p+
                                    self.d_l_p+
                                    self.d_f_p+
                                    self.d_o_p+
                                    self.d_l_p+
                                    self.d_s_p
                                    )
        self.kids_wear_price.set("Rs."+str(self.total_kids_wear_price))
        self.d_tax=round((self.total_kids_wear_price*0.05),2)
        self.kids_wear_tax.set("Rs."+str(self.d_tax))
 
        self.Total_bill=float(self.total_ladies_wear_price+
                              self.total_gents_wear_price+
                              self.total_kids_wear_price+
                              self.c_tax+
                              self.g_tax+
                              self.d_tax
                            ) 
        
 
 
 
    def welcome_bill(self):
        self.txtarea.delete("1.0",END)
        self.txtarea.insert(END,"\t     FABRIC HUNT ")
        self.txtarea.insert(END,f"\nBill Number : {self.bill_no.get()}")
        self.txtarea.insert(END,f"\nCustomer Name : {self.c_name.get()}")
        self.txtarea.insert(END,f"\nPhone Number : {self.c_phone.get()} ")
        self.txtarea.insert(END,f"\n===================================================")
        self.txtarea.insert(END,f"\n Products\t\t\tQTY\t\tPrice")
        self.txtarea.insert(END,f"\n===================================================")
 
        
    def bill_area(self):
 
        if self.c_name.get()=="" or self.c_phone.get()=="" :
            messagebox.showerror("Error","Customer Details are must!")
 
        elif len(self.c_phone.get())> 10 or len(self.c_phone.get())< 10:
            messagebox.showerror("Error","Customer Contact number must be 10 Digit Only!")
 
 
        else:
            self.welcome_bill()
            #============LADIES WEAR=============
            
            if self.saree.get()!=0:
                self.txtarea.insert(END,f"\n Saree\t\t\t{self.saree.get()}\t\t{self.c_s_p}")
 
            if self.l_shirt.get()!=0:
                self.txtarea.insert(END,f"\n L_Shirt\t\t\t{self.l_shirt.get()}\t\t{self.c_fc_p}")
 
            if self.gown.get()!=0:
                self.txtarea.insert(END,f"\n Gown\t\t\t{self.gown.get()}\t\t{self.c_fw_p}")
 
            if self.jeans.get()!=0:
                self.txtarea.insert(END,f"\n Jeans\t\t\t{self.jeans.get()}\t\t{self.c_hs_p}")
 
            if self.salwar_suit.get()!=0:
                self.txtarea.insert(END,f"\n Salwar Suit\t\t\t{self.salwar_suit.get()}\t\t{self.c_hg_p}")
 
            if self.kurties.get()!=0:
                self.txtarea.insert(END,f"\n Kurties\t\t\t{self.kurties.get()}\t\t{self.c_bl_p}")
 
 
            #=============GENTS WEAR=============
                
            if self.kurta_set.get()!=0:
                self.txtarea.insert(END,f"\n Kurta_Set\t\t\t{self.kurta_set.get()}\t\t{self.g_r_p}")
 
            if self.g_shirt.get()!=0:
                self.txtarea.insert(END,f"\n G_Shirt\t\t\t{self.g_shirt.get()}\t\t{self.g_f_p}")
 
            if self.trousers.get()!=0:
                self.txtarea.insert(END,f"\n Trousers\t\t\t{self.trousers.get()}\t\t{self.g_d_p}")
 
            if self.shorts.get()!=0:
                self.txtarea.insert(END,f"\n Shorts\t\t\t{self.shorts.get()}\t\t{self.g_w_p}")
 
            if self.joggers.get()!=0:
                self.txtarea.insert(END,f"\n Joggers\t\t\t{self.joggers.get()}\t\t{self.g_s_p}")
 
            if self.denim.get()!=0:
                self.txtarea.insert(END,f"\n Denim\t\t\t{self.denim.get()}\t\t{self.g_t_p}")
 
 
 
            #============KIDS WEAR=============
                
            if self.frocks.get()!=0:
                self.txtarea.insert(END,f"\n Frocks\t\t\t{self.frocks.get()}\t\t{self.d_m_p}")
 
            if self.playsuit.get()!=0:
                self.txtarea.insert(END,f"\n Playsuit\t\t\t{self.playsuit.get()}\t\t{self.d_l_p}")
 
            if self.hoodies.get()!=0:
                self.txtarea.insert(END,f"\n Hoodies\t\t\t{self.hoodies.get()}\t\t{self.d_f_p}")
 
            if self.suit.get()!=0:
                self.txtarea.insert(END,f"\n Suit\t\t\t{self.suit.get()}\t\t{self.d_o_p}")
 
            if self.t_shirts.get()!=0:
                self.txtarea.insert(END,f"\n T_shirts\t\t\t{self.t_shirts.get()}\t\t{self.d_l_p}")
 
            if self.night_wear.get()!=0:
                self.txtarea.insert(END,f"\n Night_wear\t\t\t{self.night_wear.get()}\t\t{self.d_s_p}")
 
 
 
            self.txtarea.insert(END,f"\n---------------------------------------------------")
            
            if self.ladies_wear_tax.get()!="Rs. 0.0":
                self.txtarea.insert(END,f"\nLADIES WEAR Tax\t\t\t\t\t{self.ladies_wear_tax.get()}")
 
            if self.gents_wear_tax.get()!="Rs. 0.0":
                self.txtarea.insert(END,f"\nGENTS WEAR Tax\t\t\t\t\t{self.gents_wear_tax.get()}")
 
            if self.kids_wear_tax.get()!="Rs. 0.0":
                self.txtarea.insert(END,f"\nKIDS WEAR Tax\t\t\t\t\t{self.kids_wear_tax.get()}")
 
            self.txtarea.insert(END,f"\n---------------------------------------------------")
 
            self.txtarea.insert(END,f"\nTotal Bill:\t\t\t\t\tRs.{str(self.Total_bill)}")
 
            
            self.txtarea.insert(END,f"\n---------------------------------------------------")
 
            self.save_bill()
 
    def save_bill(self):
        op=messagebox.askyesno("Save Bill","Do you want to save the bill?")
        if op > 0:
            self.bill_data=self.txtarea.get('1.0',END)
            f1=open("bills/"+str(self.bill_no.get())+".txt","w")
            f1.write(self.bill_data)
            f1.close()
            messagebox.showinfo("Saved",f"Bill Number: {self.bill_no.get()} Saved Successfully")
        else:
            return
 
    def find_bill(self):
        present="no"
        for i in os.listdir("bills/"):
            if i.split('.')[0]==self.search_bill.get():
                #f1=open(f"bills/{i}","r")
                with open(f"bills/{i}","r") as f1:
                    self.txtarea.delete('1.0',END)
                    for d in f1:
                        self.txtarea.insert(END,d)
                        #f1.close()
                        present="yes"
        if present=="no":
            messagebox.showerror("Error","Invalid Bill Number")
 
    def clear_data(self):
 
        op=messagebox.askyesno("Clear","Do you want Clear Data?")
        if op > 0:
            
            #======LADIES WEAR===============
            self.saree.set(0)
            self.l_shirt.set(0)
            self.gown.set(0)
            self.jeans.set(0)
            self.salwar_suit.set(0)
            self.kurties.set(0)
            #======GENTS WEAR=================
            self.kurta_set.set(0)
            self.g_shirt.set(0)
            self.trousers.set(0)
            self.shorts.set(0)
            self.joggers.set(0)
            self.denim.set(0)
            #======KIDS WEAR==============
            self.frocks.set(0)
            self.playsuit.set(0)
            self.hoodies.set(0)
            self.suit.set(0)
            self.t_shirts.set(0)
            self.night_wear.set(0)
            #======total tax price===========
            self.ladies_wear_price.set("")
            self.gents_wear_price.set("")
            self.kids_wear_price.set("")
            
            self.ladies_wear_tax.set("")
            self.gents_wear_tax.set("")
            self.kids_wear_tax.set("")
            
            #======customer================
            self.c_name.set("")
            self.c_phone.set("")
            
            self.bill_no.set("")
            x=random.randint(10000,99999)
            self.bill_no.set(str(x))
            self.search_bill.set("")
            self.welcome_bill()
            #======customer================
 
    def Exit_app(self):
        op=messagebox.askyesno("Exit","Do you want Exit")
        if op > 0:
            self.root.destroy()
            
        #========================================================================================================
        #                             PROGRAM EXIT
        #========================================================================================================
    
root=Tk()
obj=Bill_App(root)
root.mainloop()
