import tkinter as tk

def saludar():
    print("hola mundo")

ventana = tk.Tk()
ventana.title("Saludo")
ventana.geometry("200x100")

boton = tk.Button(ventana, text="Presionar", command=saludar)
boton.pack(pady=20)

ventana.mainloop()

otra cosa = "hola mundo"
print(otra cosa)    