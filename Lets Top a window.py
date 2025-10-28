from tkinter import*

root = Tk()
root.geometry("400x400")
root.title("main")

def topwin():
    top = Toplevel()
    top.geometry("180x200")
    top.title("top window")
    L2 = Label(top, text="This is toplevel window")
    L2.pack()
    top.mainloop()

L = Label(root, text="This is main window")
btn = Button(root, text="Click here to open another window", command=topwin)

L.pack()
btn.pack()