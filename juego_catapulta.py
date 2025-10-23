import turtle
import random
import math
import time
from palitos_de_madera import PalitosDeMadera
from gomas import Gomas
from pegamento_instantaneo import PegamentoInstantaneo
from pinzas import Pinzas

# Enemigo (romano)
class Romano:
    def __init__(self, x, y):
        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.t.shape("square")
        self.t.color("maroon")
        self.t.penup()
        self.t.shapesize(1.5, 1.0)
        self.t.goto(x, y)
        self.t.showturtle()
        self.alive = True

    def hit(self):
        if self.alive:
            self.alive = False
            self.t.hideturtle()

# Proyectil del juego con colisión
class GameProyectil:
    def __init__(self, color="gray", size=1.0, origin=(-100,0)):
        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.t.shape("circle")
        self.t.color(color)
        self.t.penup()
        try:
            self.t.turtlesize(size)
        except Exception:
            pass
        self.origin = origin
        self.t.goto(*origin)
        self.t.showturtle()

    def lanzar(self, velocidad, angulo, enemigos, jitter=0.0):
        g = 9.8
        rad = math.radians(angulo + random.uniform(-jitter, jitter))
        vx = velocidad * math.cos(rad)
        vy = velocidad * math.sin(rad)
        x0, y0 = self.origin
        t = 0.0
        dt = 0.05
        hit_any = None
        while True:
            x = x0 + vx * t
            y = y0 + vy * t - 0.5 * g * (t ** 2)
            screen_x = x
            screen_y = y - 100
            self.t.goto(screen_x, screen_y)
            for e in enemies:
                if e.alive and self.t.distance(e.t) < 25:
                    e.hit()
                    hit_any = e
                    break
            if hit_any:
                break
            t += dt
            time.sleep(0.02)
            if y < -100:
                break
        try:
            self.t.hideturtle()
        except Exception:
            pass
        return hit_any is not None

def elegir_materiales():
    print("Elige materiales (impactan en velocidad y precisión):")
    madera = input("Madera (1: Ligera, 2: Normal, 3: Robusta) [2]: ").strip() or "2"
    gomas = input("Gomas (1: Débil, 2: Normal, 3: Fuerte) [2]: ").strip() or "2"
    peg = input("Pegamento (1: Débil, 2: Normal, 3: Firme) [2]: ").strip() or "2"
    madera = madera if madera in ("1","2","3") else "2"
    gomas = gomas if gomas in ("1","2","3") else "2"
    peg = peg if peg in ("1","2","3") else "2"
    vel_mul = {"1":0.85, "2":1.0, "3":1.25}[gomas]
    jitter_base = {"1":6.0, "2":3.0, "3":1.0}[madera]
    peg_bonus = {"1":1.5, "2":1.0, "3":0.6}[peg]
    jitter = jitter_base * peg_bonus
    print(f"Materiales -> Gomas x{vel_mul}, jitter≈{jitter:.1f}°")
    return vel_mul, jitter

def crear_romanos(n):
    enemigos = []
    start_x = 150
    for i in range(n):
        x = start_x + (i % 3) * 60 + random.randint(-10, 10)
        y = -20 + (i // 3) * 40 + random.randint(-8, 8)
        enemigos.append(Romano(x, y))
    return enemigos

def main():
    pantalla = turtle.Screen()
    pantalla.setup(900, 500)
    pantalla.bgcolor("lightgreen")
import turtle
import random
import math
import time
from palitos_de_madera import PalitosDeMadera
from gomas import Gomas
from pegamento_instantaneo import PegamentoInstantaneo
from pinzas import Pinzas

# Enemigo (romano)
class Romano:
    def __init__(self, x, y):
        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.t.shape("square")
        self.t.color("maroon")
        self.t.penup()
        self.t.shapesize(1.5, 1.0)
        self.t.goto(x, y)
        self.t.showturtle()
        self.alive = True

    def hit(self):
        if self.alive:
            self.alive = False
            self.t.hideturtle()

# Proyectil del juego con colisión
class GameProyectil:
    def __init__(self, color="gray", size=1.0, origin=(-100,0)):
        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.t.shape("circle")
        self.t.color(color)
        self.t.penup()
        try:
            self.t.turtlesize(size)
        except Exception:
            pass
        self.origin = origin
        self.t.goto(*origin)
        self.t.showturtle()

    def lanzar(self, velocidad, angulo, enemigos, jitter=0.0):
        g = 9.8
        rad = math.radians(angulo + random.uniform(-jitter, jitter))
        vx = velocidad * math.cos(rad)
        vy = velocidad * math.sin(rad)
        x0, y0 = self.origin
        t = 0.0
        dt = 0.05
        hit_any = None
        while True:
            x = x0 + vx * t
            y = y0 + vy * t - 0.5 * g * (t ** 2)
            screen_x = x
            screen_y = y - 100
            self.t.goto(screen_x, screen_y)
            for e in enemies:
                if e.alive and self.t.distance(e.t) < 25:
                    e.hit()
                    hit_any = e
                    break
            if hit_any:
                break
            t += dt
            time.sleep(0.02)
            if y < -100:
                break
        try:
            self.t.hideturtle()
        except Exception:
            pass
        return hit_any is not None

def elegir_materiales():
    print("Elige materiales (impactan en velocidad y precisión):")
    madera = input("Madera (1: Ligera, 2: Normal, 3: Robusta) [2]: ").strip() or "2"
    gomas = input("Gomas (1: Débil, 2: Normal, 3: Fuerte) [2]: ").strip() or "2"
    peg = input("Pegamento (1: Débil, 2: Normal, 3: Firme) [2]: ").strip() or "2"
    madera = madera if madera in ("1","2","3") else "2"
    gomas = gomas if gomas in ("1","2","3") else "2"
    peg = peg if peg in ("1","2","3") else "2"
    vel_mul = {"1":0.85, "2":1.0, "3":1.25}[gomas]
    jitter_base = {"1":6.0, "2":3.0, "3":1.0}[madera]
    peg_bonus = {"1":1.5, "2":1.0, "3":0.6}[peg]
    jitter = jitter_base * peg_bonus
    print(f"Materiales -> Gomas x{vel_mul}, jitter≈{jitter:.1f}°")
    return vel_mul, jitter

def crear_romanos(n):
    enemigos = []
    start_x = 150
    for i in range(n):
        x = start_x + (i % 3) * 60 + random.randint(-10, 10)
        y = -20 + (i // 3) * 40 + random.randint(-8, 8)
        enemigos.append(Romano(x, y))
    return enemigos

def main():
    pantalla = turtle.Screen()
    pantalla.setup(900, 500)
    pantalla.bgcolor("lightgreen")
    pantalla.title("Catapulta - Juego")

    estructura = PalitosDeMadera()
    gomas = Gomas()
    pegamento = PegamentoInstantaneo()
    pinzas = Pinzas()

    estructura.construir()
    try:
        gomas.colocar()
    except Exception:
        pass
    pegamento.unir(estructura, gomas)
    try:
        pinzas.colocar()
    except Exception:
        pass

    vel_mul, jitter = elegir_materiales()
    try:
        num_enemigos = int(input("Número de romanos (1-9) [5]: ").strip() or "5")
    except ValueError:
        num_enemigos = 3
    enemigos = crear_romanos(n)
    base_vel = 120
    ammo = 10
    score = 0

    print("\nControles: escribe ángulo (10-80) y presiona Enter para disparar.")
    while ammo > 0 and any(e.alive for e in enemigos):
        try:
            ang = float(input(f"Ángulo (10-80) [45], tiros restantes {ammo}: ").strip() or "45")
        except ValueError:
            ang = 45.0
        velocidad = base_vel * vel_mul
        pinzas.soltar()
        time.sleep(0.12)
        proyectil = GameProyectil(color="gray", size=1.0)
        hit = proyectil.lanzar(velocidad=velocidad, angulo=ang, enemigos=enemigos, jitter=jitter)
        if hit:
            score += 1
            print("¡Has alcanzado a un romano! Score:", score)
        else:
            print("Fallo.")
        ammo -= 1

    if all(not e.alive for e in enemigos):
        print(f"¡Victoria! Eliminaste a todos. Score: {score}")
    else:
        alive = sum(1 for e in enemigos if e.alive)
        print(f"Juego terminado. Romanos restantes: {alive}. Score: {score}")

    print("Cierra la ventana para salir.")
    try:
        turtle.done()
    except turtle.Terminator:
        pass

if __name__ == "__main__":
    main()