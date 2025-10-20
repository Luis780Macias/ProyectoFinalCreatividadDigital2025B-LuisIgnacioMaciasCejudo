import tkinter as tk

# instancia de la ventana principal
ventana = tk.Tk()

# configuración de la ventana
ventana.title("Mi ventana")
ventana.geometry("400x300")

# creación de una etiqueta
etiqueta = tk.Label(ventana, text="¡Hola, Mundo!")
etiqueta.pack()

# creación de un botón
boton = tk.Button(ventana, text="Haz clic aquí")
boton.pack()

# creación de entrada de texto
entrada = tk.Entry(ventana)
entrada.pack()

# creación de un cuadro de texto múltiples líneas
cuadro_texto = tk.Text(ventana, height=5, width=30)  # <- aquí estaba el error
cuadro_texto.pack()

# creación de una casilla de verificación
casilla = tk.Checkbutton(ventana, text="Acepto los términos")
casilla.pack()

# creación de una barra de progreso (Scale)
barra_progreso = tk.Scale(ventana, from_=0, to=100, orient="horizontal")
barra_progreso.pack()

# ejecución del bucle principal de ventana
ventana.mainloop()