import turtle

class Pinzas:
    """Dibuja y controla las pinzas que sostienen el proyectil."""
    def __init__(self):
        self.t = turtle.Turtle()
        self.t.hideturtle()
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
        print("🗜️  Pinzas: proyectil liberado.")