import turtle

class PalitosDeMadera:
    """Dibuja la estructura de la catapulta."""
    def __init__(self):
        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.t.pensize(4)
        self.t.color("saddlebrown")

    def construir(self):
        self.t.penup()
        self.t.goto(-220, -120)
        self.t.pendown()
        # base triangular
        self.t.goto(-180, -60)
        self.t.goto(-140, -120)
        self.t.goto(-220, -120)
        self.t.penup()
        # refuerzo
        self.t.goto(-220, -120)
        self.t.pendown()
        self.t.goto(-260, -40)
        self.t.penup()