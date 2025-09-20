from customtkinter import *
from tkinter import messagebox
import random

def theend():
    global chance,unknown
    if "-" in to_replace:
        messagebox.showinfo(title="status",message=f"you lost the game better luck next time\nyour word was {unknown}")
        root.destroy()
    else:
        messagebox.showinfo(title="status",message=f"You won the game|  your word was {unknown}")
        root.destroy()

def updatefunc():
    update.set(f"{to_replace}")
def submitfunc():
    global frame3,to_replace,e3entry,unknown,chance,update,l2display
    x = e3entry.get()
    if x in unknown:
        for a in range(len(unknown)):
            if unknown[a]==x:
                to_replace = to_replace[0:a]+x+to_replace[a+1:]
    else:
        chance -= 1
    
    updatefunc()

    update = StringVar(name=to_replace)
    l2display = CTkLabel(frame2,text=update,height=30,width=80,font=("default",20))
    l2display.place(x=150,y=5)

    detailfunc()

    if chance==0 or "-" not in to_replace:
        theend()

def detailfunc():
    global frame3,unknown,chance,to_replace
    l4info = CTkLabel(frame3,text=f"your chances remaning are {chance}",height=30,width=80,font=("default",17))
    l4info.place(x=10,y=35)



root = CTk()
root.title("hangman")
root.geometry("600x250")
root._set_appearance_mode("light")

words = ["computer","comuflage","imposible","avengers","creativity","quantity","qulaitivity","payment","passwords","personal","torrfin","ascelard","elvi","iris","erenheld","canute","thoras","ervin"]

unknown = random.choice(words)
to_replace = "-"*len(unknown)
update = StringVar(name=to_replace)
chance = 7

#frame 1
frame1 = CTkFrame(root,height=60,width=590)
frame1.pack(side=TOP,pady=10)

l1name = CTkLabel(frame1,text="Hangman game ⚓",font=("default",20,"bold"))
l1name.place(x=20,y=10)

#frame 2
frame2 = CTkFrame(root,height=200,width=290)
frame2.pack(side=LEFT,pady=10,padx=10)

l1word = CTkLabel(frame2,text="Your word is..",height=30,width=80,font=("default",20))
l1word.place(x=10,y=5)

l2display = CTkLabel(frame2,text=update,height=30,width=80,font=("default",20))
l2display.place(x=150,y=5)

l3entry = CTkLabel(frame2,text="Enter the word",height=30,width=80,font=("default",20))
l3entry.place(x=10,y=35)

e3entry = CTkEntry(frame2,height=30,width=80,font=("default",20))
e3entry.place(x=150,y=40)

b3submit = CTkButton(frame2,text="submit",height=15,width=25,command=submitfunc)
b3submit.place(x=80,y=80)

#frame3
frame3 = CTkFrame(root,height=200,width=290)
frame3.pack(side=LEFT,pady=10,padx=10)
l1detail = CTkLabel(frame3,text="score and chance",height=30,width=80,font=("default",20))
l1detail.place(x=10,y=5)



root.mainloop()