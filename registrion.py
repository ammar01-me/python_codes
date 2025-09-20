import tkinter as t
from tkinter import messagebox

root = t.Tk()
root.title("student_info")
root.geometry("300x400")


def save_info():
    name = s_name.get()
    id = s_id.get()
    clas = s_class.get()
    f1 = open("C:\\python3.10\\project\\student_info.txt","a")
    f1.write(f"{name} having id {id} study in class {clas}")
    f1.close()

def check_info():
    if s_name and s_id and s_class:
        save_info()
        messagebox.showinfo(title="status",message="you response is saved")
    else:
        messagebox.showinfo(title="status",message="please fill all the boxes")

#name,id,class
s_name_disp = t.Label(root,text="Enter your name",fg="black",bg="white")
s_name_disp.pack()
s_name = t.Entry()
s_name.pack()

s_id_disp = t.Label(root,text="Enter your id",fg="black",bg="white")
s_id_disp.pack()
s_id = t.Entry()
s_id.pack()


s_class_disp = t.Label(root,text="Enter your class",fg="black",bg="white")
s_class_disp.pack()
s_class = t.Entry()
s_class.pack()


submit_button = t.Button(root,text="Submit",fg="blue",command=check_info)
submit_button.pack()



root.mainloop()
