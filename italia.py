import tkinter as tk

root = tk.Tk()
root.title ("Italia")
root.geometry ("800x533")

frameexplorador = tk.Frame(root,bg= "#009246")
frameexplorador.place(relx = 0, rely= 0, relheight = 1, relwidth = 0.33)
quadrado = tk.Frame(root, bg= "white")
quadrado.place (relx= 0.33, rely= 0, relheight= 1, relwidth= 0.34)
vermelho = tk.Frame (root, bg= "#CE2B37")
vermelho.place (relx= 0.67, rely=0, relheight= 1,relwidth= 0.34)
root.mainloop()
