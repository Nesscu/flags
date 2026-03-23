import tkinter as tk

root = tk.Tk()
root.title ("Paraíba")
root.geometry ("800x560")
preto = tk.Frame (root, bg= "black")
preto.place (relx= 0, rely= 0, relheight= 1, relwidth= 0.33)
vermelho = tk.Frame (root, bg= "red")
vermelho.place (relx = 0.33, rely= 0, relheight= 1, relwidth= 0.67)
nego = tk.Label (vermelho, text= "NEGO", fg= "white", bg= "red", font= ("Helvetica", 70, "bold"))
nego.place (relx= 0.3,rely= 0.42)

root.mainloop ()
