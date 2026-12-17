from tkinter import *
from tkinter import ttk

class DrawApp:

    def __init__(self):
        
        self.root = Tk()
        self.root.title("Drawing App")
        self.root.geometry("500x500")
        self.root.resizable(False,False)

        self.pad = Canvas(self.root,bg= "white")
        self.pad.pack(fill= "both",expand=True)
        self.pos = [0,0]
        self.pad.bind("<Button-1>",self.start)
        self.pad.bind("<B1-Motion>",self.stroke)

        self.erase_button = ttk.Button(self.root,text= "Erase",command=lambda: self.pad.delete("all"))
        self.erase_button.pack()


    def start(self,e):
        self.pos[0] = e.x
        self.pos[1] = e.y

    def stroke(self,e):
        self.pad.create_line(self.pos[0],self.pos[1],e.x,e.y,fill="black")
        self.pos[0] = e.x
        self.pos[1] = e.y

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = DrawApp()
    app.run()    

    

    