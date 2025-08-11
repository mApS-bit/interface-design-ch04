import turtle
import poligon
import flowers
import move as m

screen = turtle.Screen()
screen.setup(width=800, height=400)
bob = turtle.Turtle()
bob.speed(0)  # para que dibuje rápido

# Posición inicial para las flores
m.move(bob, -100)
flowers.flower(bob, 7, 60.0, 60.0)

m.move(bob, 100)
flowers.flower(bob, 10, 40.0, 80.0)

m.move(bob, 100)
flowers.flower(bob, 20, 140.0, 20.0)

# Bajar la tortuga para dibujar los polígonos bajo cada flor

# Primer polígono bajo la primera flor
m.move(bob, -200)   # regreso al punto inicial (después de mover +100 y +100)
m.move_down(bob, 120)
poligon.draw_pie(bob, 5, 40)

# Segundo polígono bajo la segunda flor
m.move(bob, 100)
m.move_down(bob, 0)  # ya estamos abajo, no bajamos más
poligon.draw_pie(bob, 7, 30)

# Tercer polígono bajo la tercera flor
m.move(bob, 100)
m.move_down(bob, 0)
poligon.draw_pie(bob, 9, 30)

bob.hideturtle()
turtle.done()
