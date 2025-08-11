import turtle

def move(t, length):
    """Mueve la tortuga hacia adelante sin dibujar."""
    t.penup()
    t.forward(length)
    t.pendown()

def move_up(t, length):
    """Mueve la tortuga hacia arriba sin dibujar."""
    t.penup()
    t.left(90)
    t.forward(length)
    t.right(90)
    t.pendown()

def move_left(t, length):
    """Mueve la tortuga hacia la izquierda sin dibujar."""
    t.penup()
    t.backward(length)
    t.pendown()

def move_down(t, length):
    """Mueve la tortuga hacia abajo sin dibujar."""
    t.penup()
    t.right(90)
    t.forward(length)
    t.left(90)
    t.pendown()
