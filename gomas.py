import turtle

class Gomas:
    """Dibuja las ligas elásticas de la catapulta."""
    def __init__(self):
        self.t = turtle.Turtle()
        self.t.hideturtle()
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