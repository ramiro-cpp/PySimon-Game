# 🎮 PySimon Game

Juego de memoria estilo "Simón dice" hecho en Python con interfaz gráfica (Tkinter). El juego muestra una secuencia de colores que se va alargando en cada ronda, y el jugador debe repetirla correctamente para sumar puntos.

## ¿Cómo se juega?

1. Al iniciar, se te pide un nickname.
2. La aplicación muestra una secuencia de colores parpadeando.
3. Tenés que repetir la secuencia haciendo clic en los botones correspondientes.
4. Si acertás, la secuencia crece una posición más y sigue la siguiente ronda.
5. Si te equivocás, termina el juego y se muestra tu puntaje final.
6. Los mejores puntajes (nombre, puntos, fecha y hora) quedan guardados y se pueden consultar desde el menú **Puntajes → Ver Puntajes**.

## Tecnologías

- **Python 3.12**
- **Tkinter** (interfaz gráfica, incluida en la librería estándar)
- **JSON** (persistencia del ranking de puntajes)

No requiere instalar dependencias externas.

## Estructura del proyecto

```
Juego/
├── main.py                       # Interfaz gráfica y lógica del juego
├── Clase_Jugador.py                # Modelo de datos de un jugador (nombre, puntos, fecha, hora)
└── Clase_GestorJugadores.py         # Persistencia: cargar, guardar y ordenar el ranking
```

## Diseño orientado a objetos

- **`Jugador`**: encapsula los datos de cada partida jugada (atributos privados con getters) y sobrecarga el operador `>` para poder ordenar jugadores por puntaje directamente.
- **`GestorJugadores`**: se encarga de leer y escribir el archivo `pysimonpuntajes.json`, y de decidir si un nuevo puntaje reemplaza al anterior de un mismo jugador.
- **`Aplicacion`**: maneja toda la interfaz (ventana, botones, menú) y la lógica del juego (secuencia, turnos, puntaje).

## Cómo correrlo localmente

1. Clonar el repositorio y entrar a la carpeta del proyecto.
2. Ejecutar:
   ```bash
   python main.py
   ```
3. ¡A jugar! El archivo `pysimonpuntajes.json` con el ranking se genera automáticamente la primera vez que se juega una partida.

## Notas

Proyecto desarrollado para practicar Programación Orientada a Objetos: encapsulamiento, sobrecarga de operadores y separación de responsabilidades entre interfaz, modelo y persistencia de datos.
