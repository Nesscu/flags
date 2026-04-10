import tkinter as tk

root = tk.Tk ()
root.title ("Alemanha")
root.geometry ("800x480")

preto = tk.Frame (root, bg = "#000000")
preto.place (relx = 0, rely = 0, relheight = 0.33, relwidth = 1)

vermelho = tk.Frame (root, bg = "#DD0000")
vermelho.place (relx = 0, rely = 0.33, relheight= 0.33, relwidth= 1)

dourado = tk.Frame (root, bg = "#FFCE00")
dourado.place (relx= 0, rely = 0.66, relheight= 0.34, relwidth= 1)

root.mainloop ()
