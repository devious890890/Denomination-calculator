from tkinter import *

root = Tk()
root.geometry("400x300")
root.title("Main")

def topwindow ():
    top = Toplevel()
    top.geometry("180x180")
    top.title("TopLevle window")
    l2 = Label(top, text ="This is a Toplevel window")
    l2.pack()

    top.mainloop()

l = Label(root, text = "This is a root window")
btn = Button(root, text = "Click here to go to another window", command = topwindow)

l.pack()
btn.pack()

root.mainloop()

    