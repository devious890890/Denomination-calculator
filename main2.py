from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk
root.title("Opening window")
root.geometry("650x400")
root.configure(bg = "lightblue")

upload = Image.open("background1.jpeg")
upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)

label = Label(root, image = image)
label.place(x = 120, y = 80)

label1 = Label(root, text = "HEy there user welcome to denomination calculator", bg = "lightblue")
label1.pack(relx = 0.5, y = 280, anchor = CENTER)

def msg():
   msg = messagebox.showinfo( "Alert", " do you want to enter denomination calculator")
   if msg == "ok":
      topwin()

button1 = Button(root, text = "lets get started", bg = "brown", command = msg())
button1.place(x = 260, y = 360)

def topwin():
   top = Toplevel()
   top.configure(bg = "lightgrey")
   top.geometry("600x350x50+50")
   top.title("Denomination calculator")

   label2 = Label(top, text = "enter total amount", bg ="lightgrey")
   entry = Entry(top)

   lbl = Label(top, text="Here are all the number of denominatons")

   top1 = Label(top, text = "2000")
   top2 = Label(top, text="500")
   top3 = Label(top, "100")

   entry1 = Entry(top)
   entry2 = Entry(top)
   entry3 = Entry(top)

   def calculations():
    try:
        amount = int(entry.get())
        note2000 = amount //2000
        amount %= 2000

        note500 = amount // 500
        amount %= 500

        note100 = amount//100

        entry1.delete(0, END)
        entry2.delete(0, END)
        entry3.delete(0, END)

    ec
 
