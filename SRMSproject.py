from tkinter import*
from PIL import Image,ImageTk #pip install pillow
from Desktop.P2classes import inst_classes

class RMS:
    def __init__(self,root):
        self.root=root
        self.root.title("Student Result Managemnet System")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="white")

        #-----ICONS-----
        img=Image.open("Desktop\LC logo.jpg")
        img = img.resize((30, 30))    # specify (width, height)
        self.logo_dash=ImageTk.PhotoImage(img)

        #-----TITLE-----
        title=Label(self.root,text="Student Result Management System",padx=10,compound=LEFT,image=self.logo_dash,font=("groudy old style",20,"bold"),bg="#033054",fg="white").place(x=0,y=0,relwidth=1,height=50)

        #------MENU----
        M_frame=LabelFrame(self.root,text="Main Menu",font=("Times new roman",15),bg="white")
        M_frame.place(x=10,y=70,width=1340,height=70)

        btn_classes=Button(M_frame,text="Classes",font=("goudy old style",15,"bold"),bg='#0b5377',fg="white",cursor="hand2",command=self.add_classes).place(x=20,y=5,width=200,height=35)
        btn_student=Button(M_frame,text="Student",font=("goudy old style",15,"bold"),bg='#0b5377',fg="white",cursor="hand2").place(x=240,y=5,width=200,height=35)
        btn_result=Button(M_frame,text="Result",font=("goudy old style",15,"bold"),bg='#0b5377',fg="white",cursor="hand2").place(x=460,y=5,width=200,height=35)
        btn_view=Button(M_frame,text="View Student Result",font=("goudy old style",15,"bold"),bg='#0b5377',fg="white",cursor="hand2").place(x=680,y=5,width=200,height=35)
        btn_logout=Button(M_frame,text="Logout",font=("goudy old style",15,"bold"),bg='#0b5377',fg="white",cursor="hand2").place(x=900,y=5,width=200,height=35)
        btn_exit=Button(M_frame,text="Exit",font=("goudy old style",15,"bold"),bg='#0b5377',fg="white",cursor="hand2").place(x=1120,y=5,width=200,height=35)
        
        #-----CONTENT_WINDOW-----
        self.bg_img=Image.open("Desktop\pjbackground.jpg")
        self.bg_img=self.bg_img.resize((920,350))
        self.bg_img=ImageTk.PhotoImage(self.bg_img)

        self.lbl_bg=Label(self.root,image=self.bg_img).place(x=400,y=180,width=920,height=350)

        #----UPDATE_DETAILS----
        self.lbl_classes=Label(self.root,text="Total classes\n [3rd-12th]",font=("goudy old style",20),bd=10,relief=RIDGE,bg="#e43b06",fg="white")
        self.lbl_classes.place(x=400,y=530,width=300,height=100)

        self.lbl_student=Label(self.root,text="Total students\n [3rd-12th]",font=("goudy old style",20),bd=10,relief=RIDGE,bg="#0676ad",fg="white")
        self.lbl_student.place(x=710,y=530,width=300,height=100)

        self.lbl_result=Label(self.root,text="Total result\n [3rd-12th]",font=("goudy old style",20),bd=10,relief=RIDGE,bg="#154311",fg="white")
        self.lbl_result.place(x=1020,y=530,width=300,height=100)



        #-----FOOTER-----
        footer=Label(self.root,text="SRMS-Student Result Management System\n Contact us for any technical issues: 91XXXXXX23",font=("groudy old style",15),bg="#262626",fg="white").pack(side=BOTTOM,fill=X)
    
    def add_classes(self):
        self.new_win=Toplevel(self.root)
        self.new_obj=inst_classes(self.new_win)



if __name__ == "__main__":
    root=Tk()
    obj=RMS(root)
    root.mainloop()