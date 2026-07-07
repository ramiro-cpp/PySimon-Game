class Jugador:
    __nombre: str
    __puntos: int
    __fecha: None
    __hora : None

    def __init__(self, nombre, puntos, fecha, hora):
        self.__nombre = nombre
        self.__puntos = puntos
        self.__fecha = fecha
        self.__hora = hora

    def getNombre (self):
        return self.__nombre
    
    def getPuntos (self):
        return self.__puntos
    
    def getFecha (self):
        return self.__fecha
    
    def getHora (self):
        return self.__hora
    
    def __gt__(self, otro):
        return self.__puntos > otro.__puntos