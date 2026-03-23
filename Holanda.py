import tkinter as tk

root = tk.Tk()
root.title ("Paises Baixos")
root.geometry("400x400")

vermelho = tk.Frame(root, bg="#AE1C28")
vermelho.place(relx = 0, rely = 0, relheight = 0.33, relwidth = 1)
branco = tk.Frame(root, bg="white")
branco.place(relx= 0, rely= 0.33, relheight= 0.34 , relwidth= 1)
azul = tk.Frame(root, bg= "#21468B")
azul.place (relx= 0, rely= 0.67, relheight= 0.33, relwidth= 1)

root.mainloop()
