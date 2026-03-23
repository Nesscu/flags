import tkinter as tk

root = tk.Tk()
root.title ("França")
root.geometry ("400x400")

frameexplorador = tk.Frame(root,bg= "#002654")
frameexplorador.place(relx = 0, rely= 0, relheight = 1, relwidth = 0.33)
quadrado = tk.Frame(root, bg= "white")
quadrado.place (relx= 0.33, rely= 0, relheight= 1, relwidth= 0.34)
vermelho = tk.Frame (root, bg= "#EF4135")
vermelho.place (relx= 0.67, rely=0, relheight= 1,relwidth= 0.34)
root.mainloop()
