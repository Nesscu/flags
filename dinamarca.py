import tkinter as tk

root = tk.Tk()
root.title ("Dinamarca")
root.geometry("512x288")

vermelho =  tk.Frame(root, bg="#C60C30")
vermelho.place(relx = 0, rely = 0, relheight = 1, relwidth = 1)

retangulo1= tk.Frame(root, bg= "white")
retangulo1.place (relx=0.29, rely= 0, relheight= 1, relwidth= 0.0899)

retangulo2 = tk.Frame(root, bg= "white")
retangulo2.place (relx=0, rely= 0.42, relheight= 0.141, relwidth= 1)
root.mainloop()
