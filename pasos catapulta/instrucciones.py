# Codigo para crear la catapulta
# Lista de módulos/archivos que componen el proyecto:
# catapulta.py                # Programa principal (montaje + disparo)
# palitos_de_madera.py        # Estructura del marco
# gomas.py                    # Ligas elásticas
# pegamento_instantaneo.py    # Ensambla las piezas
# pinzas.py                   # Sostiene el proyectil
# proyectil.py                # Bola o piedra

# Alternativamente, si quieres manipular esta lista desde el código:
catapulta_romana_objetos = [
    "catapulta.py",              # Programa principal (montaje + disparo)
    "palitos_de_madera.py",      # Estructura del marco
    "gomas.py",                  # Ligas elásticas
    "pegamento_instantaneo.py",  # Ensambla las piezas
    "pinzas.py",                 # Sostiene el proyectil
    "proyectil.py",              # Bola o piedra
]

import turtle

class PalitosDeMadera:
    def __init__(self):
        self.t = turtle.Turtle()
        self.t.pensize(4)
        self.t.color("saddlebrown")
        self.t.hideturtle()

    def construir(self):
        # Estructura triangular base
        self.t.penup()
        self.t.goto(-220, -120)
        self.t.pendown()
        self.t.goto(-180, -60)
        self.t.goto(-140, -120)
        self.t.goto(-220, -120)
        self.t.penup()

        # Refuerzo trasero
        self.t.goto(-220, -120)
        self.t.pendown()
        self.t.goto(-260, -40)
        self.t.penup()

import turtle

class Gomas:
    def __init__(self):
        self.t = turtle.Turtle()
        self.t.pensize(3)
        self.t.color("black")

    def colocar(self):
        self.t.penup()
        self.t.goto(-180, -60)
        self.t.pendown()
        self.t.goto(-100, 0)
        self.t.penup()
        self.t.goto(-140, -120)
        self.t.pendown()
        self.t.goto(-100, 0)
        self.t.hideturtle()
class PegamentoInstantaneo:
    def __init__(self):
        print("🧴 Pegamento instantáneo listo para ensamblar las piezas.")

    def unir(self, pieza1, pieza2):
        print(f"➡️ Uniendo {pieza1.__class__.__name__} con {pieza2.__class__.__name__}...")

import turtle

class Pinzas:
    def __init__(self):
        self.t = turtle.Turtle()
        self.t.pensize(3)
        self.t.color("darkgrey")

    def colocar(self):
        self.t.penup()
        self.t.goto(-100, 0)
        self.t.pendown()
        self.t.goto(-80, 20)
        self.t.goto(-100, 0)
        self.t.hideturtle()

    def soltar(self):
        print("🗜️  Las pinzas liberan el proyectil... ¡lanzamiento!")

import turtle
import math
import time

class Proyectil:
    def __init__(self, color="gray"):
        self.bola = turtle.Turtle()
        self.bola.shape("circle")
        self.bola.color(color)
        self.bola.penup()
        self.bola.goto(-100, 0)

    def lanzar(self, velocidad=100, angulo=45):
        g = 9.8
        rad = math.radians(angulo)
        vx = velocidad * math.cos(rad)
        vy = velocidad * math.sin(rad)
        x0, y0 = -100, 0
        t = 0
        dt = 0.05

        while True:
            x = x0 + vx * t
            y = y0 + vy * t - 0.5 * g * (t ** 2)
            self.bola.goto(x, y - 100)
            t += dt
            time.sleep(0.02)
            if y < -100:
                break

        print("💥 El proyectil ha impactado contra el objetivo.")
import turtle
from palitos_de_madera import PalitosDeMadera
from gomas import Gomas
from pegamento_instantaneo import PegamentoInstantaneo
from pinzas import Pinzas
from proyectil import Proyectil
import time

def elegir_preset():
    presets = {
        "1": {"nombre": "Entrenamiento", "velocidad": 90,  "angulo": 35},
        "2": {"nombre": "Batalla",       "velocidad": 130, "angulo": 45},
        "3": {"nombre": "Larga distancia","velocidad": 150, "angulo": 50},
        "4": {"nombre": "Personalizado"}
    }
    print("\nPresets disponibles:")
    for k, v in presets.items():
        if "nombre" in v:
            print(f"{k}. {v['nombre']}" + (f" (v={v['velocidad']}, a={v['angulo']})" if "velocidad" in v else ""))
    elec = input("Elige preset (1-4): ").strip()
    if elec not in presets:
        print("Selección inválida, usando Entrenamiento.")
        elec = "1"
    if elec != "4":
        return presets[elec]["velocidad"], presets[elec]["angulo"]
    # personalizado
    try:
        vel = float(input("Velocidad (ej. 110): ").strip() or "110")
        ang = float(input("Ángulo (grados, ej. 40): ").strip() or "40")
    except ValueError:
        print("Valores inválidos, usando 110 y 40.")
        vel, ang = 110, 40
    return vel, ang

def pedir_proyectil():
    color = input("Color del proyectil (ej. gray, red) [gray]: ").strip() or "gray"
    try:
        tam = float(input("Tamaño del proyectil (escala, ej. 1.0) [1.0]: ").strip() or "1.0")
        tam = max(0.2, min(tam, 4.0))
    except ValueError:
        tam = 1.0
    return color, tam

def main():
    pantalla = turtle.Screen()
    pantalla.bgcolor("lightblue")
    pantalla.title("Catapulta romana por Alex 🏹 (mejorada)")

    # Crear piezas (clases definidas arriba en el mismo archivo)
    estructura = PalitosDeMadera()
    gomas = Gomas()
    pegamento = PegamentoInstantaneo()
    pinzas = Pinzas()

    # Dibujar estructura y ensamblar una vez
    estructura.construir()
    gomas.colocar()
    pegamento.unir(estructura, gomas)
    pinzas.colocar()

    while True:
        velocidad, angulo = elegir_preset()
        color, tam = pedir_proyectil()

        # Crear proyectil con ajustes
        bola = Proyectil(color=color)
        try:
            bola.bola.turtlesize(tam)
        except Exception:
            pass
        # Asegurar posición inicial
        bola.bola.penup()
        bola.bola.goto(-100, 0)

        print(f"\nCaracterísticas del disparo -> Velocidad: {velocidad}, Ángulo: {angulo}, Color: {color}, Tamaño: {tam}")
        input("Presiona Enter para soltar y lanzar...")

        pinzas.soltar()
        # pequeño retardo visual antes del lanzamiento
        time.sleep(0.25)
        bola.lanzar(velocidad=velocidad, angulo=angulo)

        otra = input("¿Quieres otro disparo? (s/n) [n]: ").strip().lower() or "n"
        if otra != "s":
            break
        # limpiar proyectil anterior (no limpiar toda la pantalla para no borrar la estructura)
        try:
            bola.bola.hideturtle()
        except Exception:
            pass

    print("Sesión finalizada. Cierra la ventana para salir.")
    try:
        turtle.done()
    except turtle.Terminator:
        pass

if __name__ == "__main__":
    main()