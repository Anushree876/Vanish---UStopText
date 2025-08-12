from tkinter import *
import time
from PIL import Image, ImageTk
background="#8AB2A6"
font=("Courier",14)

class text_disappear:
    def __init__(self,window):
        self.window=window
        self.is_typing=False
        self.start_time=0
        self.fade_job=None
        self.game_over=False
        self.window.title("Boom !! Vanish ")
        self.window.geometry("770x500")
        self.window.config(bg=background, padx=10, pady=10)

        self.title=Label(self.window,text="✧ Vanish ✧ ",bg=background,font=("Lucida Handwriting",35,"bold"))
        self.title.grid(column=0,columnspan=3,row=0,pady=10)

        self.canvas=Canvas(width=200,height=200,bg=background,highlightthickness=0)
        self.canvas.grid(column=0,row=1,columnspan=3,pady=10)
        self.logo=PhotoImage(file="logo.png")
        self.canvas.create_image(100,100,image=self.logo)


        self.type_label = Label(window, text="Type Here :", bg=background, font=("Courier",17,"bold"))
        self.type_label.grid(column=0, row=2)

        self.text_box = Text(window, height=5, width=67, font=font)
        self.text_box.grid(column=0, row=3,columnspan=3)
        # self.text_box.config(insertontime=0)  # turns off cursor blinking

        self.text_box.bind('<KeyRelease>', self.on_key_released)
        self.text_box.bind('<KeyPress>', self.on_key_press)

        self.check_typing()

    def show_game_over(self):
        self.popup=Toplevel(window)
        self.popup.geometry("400x200")
        self.popup.title("Game over")
        Label(self.popup,text="GAME OVER",font=font).pack()
        Button(self.popup,text="Try Again" ,font=font,command=self.reset_game).pack()

    def fade_text(self,index=0):

        colors = [
        '#000000', '#030303', '#050505', '#080808', '#0d0d0d', '#111111',
        '#161616', '#1c1c1c', '#232323', '#2a2a2a', '#313131', '#393939',
        '#424242', '#4b4b4b', '#545454', '#5e5e5e', '#686868', '#737373',
        '#7e7e7e', '#8a8a8a', '#969696', '#a2a2a2', '#aeaeae', '#bababa',
        '#c6c6c6', '#d0d0d0', '#d8d8d8', '#dcdcdc', '#e0e0e0', '#e3e3e3',
        '#ffffff', '#ffffff'
    ]
        if index < len(colors) :
            self.text_box.config(fg=colors[index])
            self.fade_job=window.after(100,lambda :self.fade_text(index+1))
            current_time=time.time()
        else:
            self.text_box.delete("1.0",END)
            self.fade_job=None
            self.start_time=0
            self.game_over=True

    def reset_game(self):
        self.popup.destroy()
        self.text_box.config(state="normal")
        self.text_box.delete("1.0", END)
        self.text_box.config(fg="#000000")
        self.is_typing = False
        self.start_time = 0
        self.fade_job = None
        self.game_over = False

    def check_typing(self):
        global is_typing,start_time, fade_job,game_over
        if self.game_over:
            self.show_game_over()
            self.text_box.config(state="disabled")
            return

        elif not self.is_typing and self.start_time !=0  :
            delay=time.time() - self.start_time
            if delay > 5 and self.fade_job is None:
                print("Stop typing ")
                self.fade_text()
        else:
            self.text_box.config(fg="#000000")

        window.after(500,self.check_typing)
    def on_key_released(self,e):
        global is_typing,start_time
        self.is_typing=False
        self.start_time=time.time()

    def on_key_press(self,e):
        global is_typing,start_time,fade_job
        self.is_typing=True
        self.start_time =0
        self.text_box.config(fg="#000000")

        if self.fade_job is not None:
            self.window.after_cancel(self.fade_job)
            self.fade_job=None


window=Tk()
text_app=text_disappear(window)

window.mainloop()



