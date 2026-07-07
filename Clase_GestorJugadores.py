from Clase_Jugador import Jugador
from datetime import datetime
import tkinter as tk
import json

class GestorJugadores:
    __jugadores: list

    def __init__ (self):
        self.__jugadores = self.cargarJugadores ()

    def cargarJugadores (self):
        try:
            with open ("pysimonpuntajes.json", "r") as archivo:
                datos = json.load (archivo)
                return [Jugador (d["_Jugador__nombre"], d["_Jugador__puntos"], d["_Jugador__fecha"], d["_Jugador__hora"]) for d in datos]
        except FileNotFoundError:
            return []
        
    def guardarJugador (self):
        with open("pysimonpuntajes.json", "w") as archivo:
            json.dump ([p.__dict__ for p in self.__jugadores], archivo, indent = 4)
        
    def agregarOReemplazar (self, jugador):
        for unJugador in self.__jugadores:
            if unJugador.getNombre () == jugador.getNombre ():
                if jugador.getPuntos () > unJugador.getPuntos ():
                    self.__jugadores.remove (unJugador)
                    self.__jugadores.append (jugador)
                    self.__jugadores.sort (reverse = True)
                    self.guardarJugador ()
                return
        self.__jugadores.append (jugador)
        self.__jugadores.sort (reverse = True)
        self.guardarJugador ()
        
    def agregarDatos (self, nombre, puntos):
        current_time = datetime.now ()
        jugador = Jugador (
            nombre,
            puntos,
            current_time.strftime ("%Y-%m-%d"),
            current_time.strftime ("%H:%M:%S")
        )
        self.agregarOReemplazar (jugador)
        
    def mostrarLista (self, cajaDeTexto):
        for jugador in self.__jugadores:
            cajaDeTexto.insert (tk.END, f"{jugador.getNombre ()}\t{jugador.getPuntos ()}\t{jugador.getFecha ()}\t{jugador.getHora ()}\n")