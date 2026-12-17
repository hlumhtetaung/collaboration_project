from tkinter import *
from tkinter import ttk
from PIL import ImageGrab
import numpy as np

class DrawApp:

    def __init__(self)->None:

        """
        Initialize the App instance
        Build Each widgets
        """

        #Building Root Window
        self.root:Tk = Tk()
        self.root.title("Drawing App")
        self.root.geometry("500x500")
        self.root.resizable(False,False)

        #Building Canvas to Draw
        self.pad:Canvas = Canvas(self.root,bg= "white")
        self.pad.pack(fill= "both",expand=True)
        self.pad.bind("<Button-1>",self._set_pointer_pos)
        self.pad.bind("<B1-Motion>",self._stroke)

        #Pointer pos
        self.p_pos = [0,0]

        #Building Erase Buttonn
        self.erase_button:ttk.Button = ttk.Button(self.root,text= "Erase",command=lambda: self.pad.delete("all"))
        self.erase_button.pack(side = "left")

        #Building Test Button
        self.test_button:ttk.Button = ttk.Button(self.root,text = "Test",command=self.get_pic)
        self.test_button.pack(side= "right")


    def _set_pointer_pos(self,e)->None:
        """
        Set pointer position to self.pos
        """
        self.p_pos[0] = e.x
        self.p_pos[1] = e.y

    def _stroke(self,e)->None:
        """
        Draw line along the mouse movement
        """
        self.pad.create_oval(self.p_pos[0],self.p_pos[1],e.x,e.y,width=40,fill="black")
        self.p_pos[0] = e.x
        self.p_pos[1] = e.y

    def run(self)->None:
        """
        Start the applicaiton mainloop
        """
        self.root.mainloop()

    def get_pic(self)->None:
        x = self.pad.winfo_rootx()
        y = self.pad.winfo_rooty()
        x1 = x + self.pad.winfo_width()
        y1 = y + self.pad.winfo_height()
        img = ImageGrab.grab((x,y,x1,y1)).convert("L").resize((27,27))
        data = 1-(np.array(img) / 255)
        img.save("image.jpg") #for teting purpose


if __name__ == "__main__":
    app = DrawApp()
    app.run()    

    

    