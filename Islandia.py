import tkinter as tk


root = tk.Tk()
root.title ("Islandia")
root.geometry ("800x576")
azulesquerdo = tk.Frame (root, bg = "#02529C")
azulesquerdo.place (relx= 0, rely= 0, relheight= 0.389, relwidth= 0.28)

azuldireito = tk.Frame (root, bg = "#02529C")
azuldireito.place (relx= 0.44, rely = 0, relheight= 0.389, relwidth= 0.56)

azulinfdi = tk.Frame (root, bg = "#02529C")
azulinfdi.place (relx= 0, rely= 0.611, relheight= 0.389, relwidth= 0.28)

azulinfes = tk.Frame (root, bg= "#02529C")
azulinfes.place (relx= 0.44, rely= 0.611, relheight= 0.389, relwidth= 0.56)

vermelho1 = tk.Frame (root, bg= "#DC1E35")
vermelho1.place (relx= 0.32, rely= 0, relheight= 1, relwidth= 0.08)

vermelho2 = tk.Frame (root, bg= "#DC1E35")
vermelho2.place (relx= 0, rely= 0.444, relheight= 0.111, relwidth= 1)

root.mainloop ()
