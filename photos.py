from tkinter import Tk, Button, PhotoImage

root = Tk()

icon = PhotoImage(file="play.png")  # load an image
button = Button(root, image=icon, text="Play", compound="left")
button.pack(pady=20)

root.mainloop()
