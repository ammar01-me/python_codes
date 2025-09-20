from customtkinter import *
root = None
count = 0
update = None

def click():
    global root,count,update
    count += 1
    update.set(f"the count is... {count}")
def display_count(root):
    global update
    update = StringVar()
    l2 = CTkLabel(root,textvariable=update,font=("ariel",25),bg_color="white",text_color="black")
    l2.place(x=60,y=80)
def exitfunc():
    global root
    root.destroy()

def main():
    global root,update
    root  = CTk()
    root.title("counter")
    root.geometry("350x250")
    root._set_appearance_mode("light")

    l1 = CTkLabel(root,text="click the button to count ⬇",font=("ariel",25),bg_color="white",text_color="black")
    l1.place(x=20,y=30)


    b1 = CTkButton(root,text="click",font=("ariel",25),command=click)
    b1.place(x=80,y=120)

    b2 = CTkButton(root,text="exit",font=("ariel",25),command=exitfunc)
    b2.place(x=80,y=170)
    display_count(root)
    root.mainloop()

main()