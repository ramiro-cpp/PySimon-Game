from Clase_GestorJugadores import GestorJugadores
from tkinter import simpledialog, messagebox
import tkinter as tk
import random
import json

class Aplicacion:
    __nickname: None
    __ventana: None
    __colores: None
    __botones: None
    __secuencia: None
    __puntaje: int

    def __init__ (self, gestorJ):
        self.__nickname = simpledialog.askstring ("Jugador", "Ingresa tu nombre de jugador:")
        self.__ventana = tk.Tk ()
        self.__ventana.title ("PySimon-Game")
        self.__ventana.configure (bg = 'black')
        self.__ventana.resizable (0, 0)
        self.__colores = ['#ff0000', '#0ff000', '#0000ff', '#ffff00']
        self.__botones = []
        self.__secuencia = []
        self.secuenciaDeUsuario = []
        self.__puntaje = 0
        self.menu (gestorJ)
        self.textos ()
        self.crearBotones (gestorJ)
        self.__ventana.after (1000, self.comienzo)
        self.__ventana.mainloop ()

    def mostrarPuntajes (self, gestorJ):
        ventanaDePuntos = tk.Toplevel (self.__ventana)
        ventanaDePuntos.title ("Lista de puntajes")
        cajaDeTexto = tk.Text (ventanaDePuntos, width=50, height=20)
        cajaDeTexto.pack (pady = 10, padx = 10)
        cajaDeTexto.insert (tk.END, "Nombres\tPuntos\tFecha\tHora\n")
        cajaDeTexto.insert (tk.END, "-"*50 + "\n")
        gestorJ.mostrarLista (cajaDeTexto)
        cajaDeTexto.config (state = tk.DISABLED)

    def menu (self, gestorJ):
        barraMenu = tk.Menu (self.__ventana)
        self.__ventana.config (menu = barraMenu)
        _menu = tk.Menu (barraMenu, tearoff = 0)
        barraMenu.add_cascade (label = "Puntajes", menu = _menu)
        _menu.add_command (label = "Ver Puntajes", command = lambda: self.mostrarPuntajes (gestorJ))
        _menu.add_separator ()
        _menu.add_command (label = "Salir", command = self.__ventana.quit)

    def textos (self):
        self.nombre = tk.Label (self.__ventana, text = f"Jugador: {self.__nickname}", fg = "white", bg = "black", font = ("Calibri", 15))
        self.nombre.grid (row = 0, column = 0, pady = 10, sticky = "w")
        self.puntos = tk.Label (self.__ventana, text = "Puntos: 0", fg = "white", bg = "black", font = ("Calibri", 15))
        self.puntos.grid (row = 0, column = 1, pady = 10, sticky = "e")

    def actualizarPuntos (self):
        self.puntos.config (text = f"Puntos: {self.__puntaje}", fg = "white", bg = "black", font = ("Calibri", 15))

    def desactivarBotones (self):
        for boton in self.__botones:
            boton.config (state = tk.DISABLED)

    def parpadeo (self, color):
        boton = next (b for b in self.__botones if b.cget ('bg') == color)
        colorOriginal = boton.cget ('bg')
        boton.config (bg = 'white')
        self.__ventana.after (500, lambda: boton.config (bg = colorOriginal))

    def activarBotones (self):
        for boton in self.__botones:
            boton.config (state = tk.NORMAL)

    def mostrarSecuencia (self):
        self.desactivarBotones ()
        for i, color in enumerate (self.__secuencia):
            self.__ventana.after (1000 * i, lambda c = color: self.parpadeo (c))
        self.__ventana.after (1000 * len (self.__secuencia), self.activarBotones)

    def siguienteRonda (self):
        self.secuenciaDeUsuario = []
        self.__secuencia.append (random.choice (self.__colores))
        self.mostrarSecuencia ()

    def comienzo (self):
        self.__secuencia = []
        self.secuenciaDeUsuario = []
        self.__puntaje = 0
        self.actualizarPuntos ()
        self.siguienteRonda ()

    def game_over (self, gestorJ):
        self.desactivarBotones ()
        messagebox.showinfo ("Game Over", f"Puntos Conseguidos: {self.__puntaje}")
        gestorJ.agregarDatos (self.__nickname, self.__puntaje)

    def secuencias (self, color, gestorJ):
        self.secuenciaDeUsuario.append (color)
        if self.secuenciaDeUsuario == self.__secuencia [:len (self.secuenciaDeUsuario)]:
            if len (self.secuenciaDeUsuario) == len (self.__secuencia):
                self.__puntaje += 1
                self.actualizarPuntos ()
                self.desactivarBotones ()
                self.__ventana.after (1000, self.siguienteRonda)
        else:
            self.game_over (gestorJ)

    def crearBotones (self, gestorJ):
        for i, color in enumerate (self.__colores):
            boton = tk.Button (self.__ventana, bg = color, width = 32, height = 15, command = lambda c = color: self.secuencias (c, gestorJ))
            boton.grid (row = (i // 2) + 1, column = i % 2, padx = 5, pady = 5)
            self.__botones.append (boton)

if __name__ == "__main__":
    gestorJ = GestorJugadores ()
    juego = Aplicacion (gestorJ)