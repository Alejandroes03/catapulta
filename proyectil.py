import turtle
import math
import time

class Proyectil:
    """Proyectil con trayectoria física básica (sin detección de enemigos)."""
    def __init__(self, color="gray", size=1.0, origin=(-100, 0)):
        self.bola = turtle.Turtle()
        self.bola.hideturtle()
        self.bola.shape("circle")
        self.bola.color(color)
        self.bola.penup()
        try:
            self.bola.turtlesize(size)
        except Exception:
            pass
        self.origin = origin
        self.bola.goto(*origin)
        self.bola.showturtle()

    def lanzar(self, velocidad=100, angulo=45, dt=0.05, sleep=0.02):
        g = 9.8
        rad = math.radians(angulo)
        vx = velocidad * math.cos(rad)
        vy = velocidad * math.sin(rad)
        x0, y0 = self.origin
        t = 0.0
        while True:
            x = x0 + vx * t
            y = y0 + vy * t - 0.5 * g * (t ** 2)
            self.bola.goto(x, y - 100)  # ajuste visual compatible con dibujo original
            t += dt
            time.sleep(sleep)
            if y < -100:
                break
        print("💥 Proyectil impactó.")
        try:
            self.bola.hideturtle()
        except Exception:
            pass