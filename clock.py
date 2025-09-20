import customtkinter as c
import time

c.set_appearance_mode("light")
root = c.CTk()
root.title("clock_timer")
root.geometry("400x150")

def print_time():
    diplay_time = time.strftime("%I:%M:%S  %p")
    digi_clock.configure(text=diplay_time)
    digi_clock.after(500,print_time)

digi_clock = c.CTkLabel(root,font=("arial",50))
digi_clock.pack()

l1 = c.CTkLabel(root,text="IST 5:PM")
l1.pack(padx=50,pady=10)
print_time()

root.mainloop()