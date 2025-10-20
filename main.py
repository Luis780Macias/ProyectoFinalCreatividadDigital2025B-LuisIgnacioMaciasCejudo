import tkinter as tk

#instancia de la ventana principal
ventana = tk.Tk()

#configuracion de la ventana
ventana.title("Mi ventana")
ventana.geometry("400x300")

#creacion de una etiqueta
etiqueta = tk.Label(ventana, text="¡Hola, Mundo!")
etiqueta.pack()

#Creacion de un boton
boton = tk.Button(ventana, text="Haz clic aquí")
boton.pack()

#creacion de entrada de texto
entrada = tk.Entry(ventana)
entrada.pack()

#Creacion de un cuadro de texto multiples lineas
cuadro_texto = tk.Text(ventana, height=+5, width=30)
cuadro_texto.pack()

#Creacion de una casilla de verificacion
casilla = tk.Checkbutton(ventana, text="Acepto los términos y condiciones")
casilla.pack()

#Creacion de una barra de progreso
barra_progreso = tk.Scale(ventana, from_=0, to=100, orient=tk.HORIZONTAL)
barra_progreso.pack()

#ejecucion del bucle princioal de ventana
ventana.mainloop()