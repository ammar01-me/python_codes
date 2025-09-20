from customtkinter import *

def output():
    global eqn
    # eqn = StringVar()
    l2 = CTkLabel(frame1,textvariable=eqn,font=("default",20))
    l2.place(x=150,y=80)

def equtaion(inp):
    global eqn
    temp = eqn.get() + inp
    eqn.set(temp)
def solution():
    global eqn
    temp = str(eval(eqn.get()))
    eqn.set(temp)
def cut():
    global eqn
    temp = eqn.get()[0:len(eqn.get())-1]
    eqn.set(temp)
def clear():
    global eqn
    eqn.set("")

root = CTk()
root.title("Calculater")
root.geometry("332x370")
root._set_appearance_mode("light")

#variable
bh = 40
bw = 68
temp = ""
eqn = StringVar(name="eqn")



frame1 = CTkFrame(root,height=120,width=312,corner_radius=30)
frame1.pack(side=TOP,padx=5,pady=5)
l1 = CTkLabel(frame1,text="Result",font=("default",20))
l1.place(x=5,y=5)

frame2 = CTkFrame(root,height=220,width=224,corner_radius=30)
frame2.pack(side=LEFT,padx=10,pady=10)

bpoint = CTkButton(frame2,text=".",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=lambda: equtaion("."))
bpoint.place(x=5,y=5)

bclearall = CTkButton(frame2,text="C",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=clear)
bclearall.place(x=73,y=5)

bcut = CTkButton(frame2,text="⬅",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=cut)
bcut.place(x=141,y=5)


bseven = CTkButton(frame2,text="7",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=lambda : equtaion("7"))
bseven.place(x=5,y=45)

beight = CTkButton(frame2,text="8",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=lambda : equtaion("8"))
beight.place(x=73,y=45)

bnine = CTkButton(frame2,text="9",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=lambda : equtaion("9"))
bnine.place(x=141,y=45)

bfour = CTkButton(frame2,text="4",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=lambda : equtaion("4"))
bfour.place(x=5,y=85)

bfive = CTkButton(frame2,text="5",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=lambda : equtaion("5"))
bfive.place(x=73,y=85)

bsix = CTkButton(frame2,text="6",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=lambda : equtaion("6"))
bsix.place(x=141,y=85)

bone = CTkButton(frame2,text="1",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=lambda : equtaion("1"))
bone.place(x=5,y=125)

btwo = CTkButton(frame2,text="2",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=lambda : equtaion("2"))
btwo.place(x=73,y=125)

bthree = CTkButton(frame2,text="3",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=lambda : equtaion("3"))
bthree.place(x=141,y=125)

bzero = CTkButton(frame2,text="0",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=lambda : equtaion("0"))
bzero.place(x=73,y=165)


frame3 = CTkFrame(root,height=220,width=88,corner_radius=30)
frame3.pack(side=LEFT,padx=5,pady=10)

bplus = CTkButton(frame3,text="+",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=lambda : equtaion("+"))
bplus.place(x=5,y=5)

bminus = CTkButton(frame3,text="-",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=lambda : equtaion("-"))
bminus.place(x=5,y=45)

bdevide = CTkButton(frame3,text="/",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=lambda : equtaion("/"))
bdevide.place(x=5,y=85)

bmultiply = CTkButton(frame3,text="*",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=lambda : equtaion("*"))
bmultiply.place(x=5,y=125)

bequal= CTkButton(frame3,text="=",height=bh,width=bw,border_width=2,fg_color="white",text_color="black",border_color="black",command=solution)
bequal.place(x=5,y=165)

output()

root.mainloop()