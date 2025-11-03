import tkinter as tk
import time
from tkinter import messagebox

BACKGROUND = "#243642"
total_words = 0
last_type_time = None #to store the last time u typed
timer_label = None
countdown_active= False

#--------functions--------------

#delete widgets let user type
def start_app():
    canvas.delete(title_label_window)
    canvas.delete(text_label_window)
    canvas.delete(start_btn_window)

    #create text box to let user type
    text_box_window = canvas.create_window(250,250,window=text_box)
    words_label_window = canvas.create_window(350,450,window=words_label)
    update_timer()  #start checking inactivity

#count words and reset timer on key press
def count_words(event=None):
    global total_words,last_type_time,countdown_active
    words = text_box.get(1.0,tk.END).strip().split()
    total_words = len(words)
    words_label.config(text=f"Words: {total_words}")

    last_type_time = time.time()   #update last typing time

    if countdown_active:   #hide timer if typing resumes
        timer_label.place_forget()
        countdown_active = False

#continuosuly check if 5 sec has passed
def update_timer():
    global last_type_time,countdown_active
    if last_type_time is not None:
        elapsed = time.time() - last_type_time

        if elapsed>= 2 and elapsed <7:
            #show timer after 2 sec of inactivity
            time_left = 7 - int(elapsed)
            if not countdown_active:
                show_timer_label()
            timer_label.config(text=f"⚠️ {time_left} seconds left!")

        elif elapsed >= 7:  #if 7 sec of inactivity delete the text
            text_box.delete(1.0, tk.END)
            hide_timer_label()
            retry = messagebox.askyesno(title="Oops..", message="You Failed! Do you want to restart?")
            last_type_time = None # stop the timer checking until user types again
            if retry:
                restart_game()
            else:
                window.destroy()  # close the Tkinter window completely

    window.after(500, update_timer)  # Check twice per second for smooth countdown

def restart_game():
    global last_type_time, countdown_active
    text_box.delete(1.0, tk.END)
    hide_timer_label()
    last_type_time = None
    countdown_active = False
    text_box.focus()

def show_timer_label():
    global timer_label, countdown_active
    countdown_active = True
    timer_label.place(x=170, y=50)  # position above text box


def hide_timer_label():
    global countdown_active
    timer_label.place_forget()
    countdown_active = False


#-----------GUI--------------------

#window set up
window = tk.Tk()
window.config(padx=50,pady=50,bg=BACKGROUND)
window.title("Disappearing Text Writing App")

#canvas set up
canvas = tk.Canvas(window,width=500,height=500,bg=BACKGROUND,highlightthickness=0)
canvas.pack()

title_label = tk.Label(text="The Text Disappearing Writing App",
                       font=("Arial",30,"bold"),
                       fg="white",
                       wraplength=450,
                       bg=BACKGROUND)
title_label_window = canvas.create_window(250,150,window=title_label)

text_label = tk.Label(text="Dont stop typing or all your progress will be gone!",
                       font=("Arial",15),
                       fg="white",
                       bg=BACKGROUND)
text_label_window = canvas.create_window(250,250,window=text_label)

start_btn = tk.Button(text="Start Writing",
                      font=("Arial",20,"bold"),
                      fg="white",
                      bg="#629584",
                      command=start_app)
start_btn_window = canvas.create_window(250,375, window=start_btn)

text_box = tk.Text(width=70,
                   height=20,
                   font=("Arial",10),
                   fg="black")
text_box.focus()
text_box.bind("<KeyRelease>",count_words)  #count words every time user hits enter

words_label = tk.Label(text="Words: 0",
                       font=("Arial",15),
                       fg="white",
                       bg=BACKGROUND)

timer_label = tk.Label(text="",
                       font=("Arial",15),
                       fg="red",
                       bg=BACKGROUND)




window.mainloop()