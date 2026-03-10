from tkinter import *

root = Tk()

root.geometry('100x100')

btn = Button(root, text='Click me !', bd='5',background="cyan", command=root.destroy)
btn1 = Button(root, text='Click me !', bd='5',background="green", command=root.destroy)


btn.pack(side='right')
btn1.pack(side='top')

root.mainloop()