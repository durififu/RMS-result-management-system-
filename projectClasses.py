from tkinter import*
from PIL import Image,ImageTk #pip install pillow
from tkinter import ttk,messagebox
import sqlite3
class inst_classes:
    def __init__(self,root):
        self.root=root
        self.root.title("Student Result Managemnet System")
        self.root.geometry("1200x480+80+170")
        self.root.config(bg="#ECB9B9")
        self.root.focus_force()
        
        #-----TITLE-----
        title=Label(self.root,text="Manage Class Details",font=("groudy old style",20,"bold"),bg="#E90C35",fg="white").place(x=10,y=15,width=1180,height=35)
        #-----VARIABLES-----
        self.var_classes=StringVar()
        self.var_fees=StringVar()
        self.var_teachers=StringVar()
        self.var_timing=StringVar()

        lbl_classname=Label(self.root,text="Class Name",font=("times new roman",20,'bold'),bg="#ECB9B9").place(x=10,y=60)
        lbl_classfees=Label(self.root,text="Class Fees",font=("times new roman",20,'bold'),bg="#ECB9B9").place(x=10,y=100)
        lbl_classteachers=Label(self.root,text="Class Teachers",font=("times new roman",20,'bold'),bg="#ECB9B9").place(x=10,y=140)
        lbl_classtiming=Label(self.root,text="Class Timing",font=("times new roman",20,'bold'),bg="#ECB9B9").place(x=10,y=180)
        #-------ENTRY FIELDS-------
        self.txt_classname=Entry(self.root,textvariable=self.var_classes,font=("times new roman",20,'bold'),bg="#ECB9B9")
        self.txt_classname.place(x=200,y=65,width=200)
        txt_classfees=Entry(self.root,textvariable=self.var_fees,font=("times new roman",20,'bold'),bg="#ECB9B9").place(x=200,y=100,width=200)
        txt_classteachers=Entry(self.root,textvariable=self.var_teachers,font=("times new roman",20,'bold'),bg="#ECB9B9").place(x=200,y=140,width=200)
        self.txt_classtiming=Entry(self.root,textvariable=self.var_timing,font=("times new roman",20,'bold'),bg="#ECB9B9")
        self.txt_classtiming.place(x=200,y=180,width=200)

        #-----BUTTONS--------
        self.btn_add=Button(self.root,text="Save",font=("Times new roman",20,"bold"),bg="red",fg="White",cursor="hand2",command=self.add)
        self.btn_add.place(x=150,y=400,width=110,height=40)
        self.btn_update=Button(self.root,text="Update",font=("Times new roman",20,"bold"),bg="red",fg="white",cursor="hand2")
        self.btn_update.place(x=270,y=400,width=110,height=40)
        self.btn_delete=Button(self.root,text="Delete",font=("Times new roman",20,"bold"),bg="red",fg="white",cursor="hand2")
        self.btn_delete.place(x=390,y=400,width=110,height=40)
        self.btn_clear=Button(self.root,text="Clear",font=("Times new roman",20,"bold"),bg="red",fg="white",cursor="hand2")
        self.btn_clear.place(x=510,y=400,width=110,height=40)

        #------------SERACH PANEL--------------
        self.var_search=StringVar()
        lbl_search_classname=Label(self.root,text="Class Name",font=("times new roman",15,'bold'),bg="#ECB9B9").place(x=720,y=60)
        txt_search_classname=Entry(self.root,textvariable=self.var_search,font=("times new roman",20,'bold'),bg="#ECB9B9").place(x=870,y=60,width=180)
        btn_search=Button(self.root,text="Search",font=("Times new roman",15,"bold"),bg="red",fg="White",cursor="hand2").place(x=1070,y=60,width=120,height=28)

        #---------CONTENT---------
        self.c_frame=Frame(self.root,bd=2,relief=RIDGE,)
        self.c_frame.place(x=720,y=100,width=470,height=340)

        scrolly=Scrollbar(self.c_frame,orient=VERTICAL)
        scrollx=Scrollbar(self.c_frame,orient=HORIZONTAL)
        self.classestable=ttk.Treeview(self.c_frame,columns=("cid","name","timing","teachers","fees"),xscrollcommand=scrollx.set,yscrollcommand=scrolly.set)
        scrollx.pack(side=BOTTOM,fill=X)
        scrolly.pack(side=RIGHT,fill=Y)
        scrollx.config(command=self.classestable.xview)
        scrolly.config(command=self.classestable.yview)
        self.classestable.heading("cid",text="Class ID")
        self.classestable.heading("name",text="Name")
        self.classestable.heading("timing",text="Timing")
        self.classestable.heading("teachers",text="Teachers")
        self.classestable.heading("fees",text="Fee Structure")
        self.classestable["show"]="headings"
        self.classestable.column("cid",width=90)
        self.classestable.column("name",width=90)
        self.classestable.column("timing",width=90)
        self.classestable.column("teachers",width=90)
        self.classestable.column("fees",width=90)
        self.classestable.pack(fill=BOTH,expand=1)
#======================================================================================
    def add(self):
        con=sqlite3.connect(database="rms.db")
        cur=con.cursor()
        try:
            if self.var_classes.get()=="":
                messagebox.showerror("Error","Class name should be required.")
            else:
                cur.execute("Select * from classes where name=?",(self.var_classes.get()))
                row=cur.fetchone()
                print(row)
                if row!=None:
                    messagebox.showerror("Error","Class name already exists.")
                else:
                    cur.execute("INSERT INTO classes (name,timing,teachers,fees) VALUES(?,?,?,?)",
                        (
                        self.var_classes.get(),
                        self.txt_classtiming.get("1.0", END),
                        self.var_teachers.get(),
                        self.var_fees.get(),
                        ))
                    con.commit()
                    messagebox.showinfo("SUCCESS","Course Added successfully",parent=self.root)
        except Exception as ex:
            messagebox.showerror('Error',f"Error due to {str(ex)}")

if __name__ == "__main__":
    root=Tk()
    obj=inst_classes(root)
    root.mainloop()