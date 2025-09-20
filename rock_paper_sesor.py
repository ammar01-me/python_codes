import random
from customtkinter import *

root = None
score = 0
update = None
choice = None
c = 0

def userchoice(u):
    if u==1:
        return "☁";
    elif u==2:
        return "📄";
    elif u==3:
        return "✂";

def compchoice(c):
    if c==1:
        return "☁";
    elif c==2:
        return "📄";
    elif c==3:
        return "✂";
def game(u):
    global c,update,choice
    c = random.randrange(1,4)  

    if c==u:
        choice.set(f"computer:-{compchoice(c)}  your choice:-{userchoice(u)}")
        update.set("tie")
    elif (c==1 and u==3) or (c==2 and u==1) or (c==3 and u==2):
        choice.set(f"computer:-{compchoice(c)}  your choice:-{userchoice(u)}")
        update.set("you lost the game,comp won")
    elif (u==1 and c==3) or (u==2 and c==1) or (u==3 and c==2):
        choice.set(f"computer:-{compchoice(c)}  your choice:-{userchoice(u)}")
        update.set("you won the game")

def result(u):
    global root,update,choice,frame1,frame2
    
    update = StringVar(name="      ")
    choice = StringVar(name="computer:-     your choice:-      ")
    CTkLabel(frame1,textvariable=choice,font=("default",20)).place(x=10,y=5)
    CTkLabel(frame2,textvariable=update,font=("default",25)).place(x=10,y=10)
    game(u)
    

def end():
    global root
    root.destroy()

def main():
    global root,score,update,choice,frame1,frame2
    root = CTk()
    root.title("rock paper scissor")
    root._set_appearance_mode("light")
    root.geometry("400x280")
    

    l1 = CTkLabel(root,text="rock paper scissors",font=("default",20))
    l1.pack()

    brock = CTkButton(root,text="rock",font=("default",35),height=40,width=40,command=lambda : result(1))
    brock.place(x=15,y=50)

    bpaper = CTkButton(root,text="paper",font=("default",35),height=40,width=40,command=lambda: result(2))
    bpaper.place(x=110,y=50)

    bscissor = CTkButton(root,text="scissor",font=("default",35),height=40,width=40,command=lambda : result(3))
    bscissor.place(x=230,y=50)

    frame1 = CTkFrame(root,height=30,width=330,bg_color="transparent")
    frame1.place(x=20,y=120)
    frame2 = CTkFrame(root,height=60,width=330,bg_color="transparent")
    frame2.place(x=20,y=170)
    bexit = CTkButton(root,text="Exit",font=("default",15),height=30,width=40,command=end)
    bexit.place(x=180,y=240)
    
    root.mainloop()


main()
