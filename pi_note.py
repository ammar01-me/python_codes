import customtkinter as c
from customtkinter import filedialog

root = c.CTk()
root.title("Pi NOTE")
root.geometry("600x600")
def b1open():
    file_path = c.filedialog.askopenfilename(defaultextension=".txt",filetypes=[("Text files","*.txt"),("All files","*.*")])
    if not file_path:
        return
    t1.delete(1.0,c.END)
    file_input = open(file_path,"r")
    text = file_input.read()
    t1.insert(text)
    root.title(f"ONENOTE {file_path}")
def b2save():
    file_path = filedialog.asksaveasfilename(defaultextension="txt",filetypes=[("Text files","*.txt"),("All files","*.*")])
    if not file_path:
        return
    file_output = open(f"{file_path}","a")
    text = t1.get(1.0, c.END)
    file_output.write(text)
    t1.delete(1.0, c.END)

def b3exit():
    global root
    root.destroy()
f1 = c.CTkFrame(root,height=40,width=580,border_width=3,border_color="white")
f1.pack(side=c.TOP,padx=10,pady=10,)

b1 = c.CTkButton(f1,text="open",corner_radius=30,font=("arial",15),height=10,width=50,border_width=2,border_color="white",command=b1open)
b1.place(x=20,y=7)

b2 = c.CTkButton(f1,text="save as",corner_radius=30,font=("arial",15),height=10,width=50,border_width=2,border_color="white",command=b2save)
b2.place(x=90,y=7)

b3 = c.CTkButton(f1,text="exit",corner_radius=30,font=("arial",15),height=10,width=50,border_width=2,border_color="white",command=b3exit)
b3.place(x=450,y=7)

f2 = c.CTkFrame(root,height=550,width=580)
f2.pack(side=c.TOP,padx=10,pady=10)


t1 = c.CTkTextbox(f2,height=550,width=570,border_width=3,border_color="white",font=("arial",25))
t1.pack()

root.mainloop()

