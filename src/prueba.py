import tkinter as tk
from tkinter import messagebox

def mostrar_mensaje():
    messagebox.showinfo("Aviso", "¡Boton Presionado!")

ventana =tk.Tk()
ventana.title("Mi primera ventana")


label = tk.Label(ventana, text="Presiona el boton para ver un mensaje")
label.pack(pady=10)
boton = tk.Button(ventana, text="Haz click aqui", command=mostrar_mensaje)
boton.pack(pady=10)

ventana.mainloop()
