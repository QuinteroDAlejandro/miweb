import tkinter as tk

def saludar():
    print("hola mundo")
    print("adios mundo")

ventana = tk.Tk()
ventana.title("saludo")
ventana.geometry("200x100")

boton = tk.Button(ventana, text="Presionar", command=saludar)
boton.pack(pady=20)

ventana.mainloop()
