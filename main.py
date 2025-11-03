import tkinter as tk

BACKGROUND = "#243642"
total_words = 0
#--------functions--------------
#delete widgets let user type
def start():
    canvas.delete(title_label_window)
    canvas.delete(text_label_window)
    canvas.delete(start_btn_window)

    #create text box to let user type
    text_box_window = canvas.create_window(250,250,window=text_box)
    words_label_window = canvas.create_window(350,450,window=words_label)

def count_words(event=None):
    global total_words
    words = text_box.get(1.0,tk.END).strip().split()
    total_words = len(words)
    words_label.config(text=f"Words: {total_words}")
    last_type_time = time.time()   #update last typing time

#continuosuly check if 5 sec has passed
def update_timer():
    global last_type_time
    if last_type_time is not None:
        elapsed = time.time() - last_type_time
        if elapsed>= 2 and elapsed <7:
            #show timer after 2 sec of inactivity
            time_left = 7 - int(elapsed)
            if not countdown_active:
                show_timer_label()
            timer_label.config(text=f"⚠️ {time_left} seconds left!")
        elif elapsed >= 7:
            text_box.delete(1.0, tk.END)
            hide_timer_label()
            retry = messagebox.showinfo(title="Oops..", message="You Failed! Do you want to restart?")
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

start_btn = tk.Button(text="Start Typing",
                      font=("Arial",20,"bold"),
                      fg="white",
                      bg="#629584",
                      command=start)
start_btn_window = canvas.create_window(250,375, window=start_btn)

text_box = tk.Text(width=70,height=20)





window.mainloop()