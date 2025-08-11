
import turtle
import math



def square(t, side_length):
    for i in range(4):
        t.fd(side_length)
        t.lt(90)

def rectangle(t, w, h):
    angle = 90.0
    for i in range(2):
        t.fd(w)
        t.lt(angle)
        t.fd(h)
        t.lt(angle)

def polygonline(t,n,length, angle):
    for i in range(n):
        t.fd(length)
        t.lt(angle)

def polygon(t, n, lenght):
    angle  =  360.0/n
    polygonline(t,n,lenght,angle)

def triangle(t, length, angle):
    angle_turn = 90.0 + angle/2
    rad_angle = angle * (math.pi/180.0)
    base = 2 * length * math.sin(rad_angle/2)
    for x , y in [(length, angle_turn), (base,angle_turn) , (length, 180-angle)]:
        polygonline(t, 1, x, y)

def arc(t, r, angle):
    """Draws an arc with the given radius and angle.

    t: Turtle
    r: radius
    angle: angle subtended by the arc, in degrees
    """
    arc_length = 2 * math.pi * r * abs(angle) / 360
    n = int(arc_length / 4) + 3
    step_length = arc_length / n
    step_angle = float(angle) / n

    # making a slight left turn before starting reduces
    # the error caused by the linear approximation of the arc
    t.lt(step_angle/2)
    polygonline(t, n, step_length, step_angle)
    t.rt(step_angle/2)

def circle(t, r):
    arc(t, r, 360)




def draw_pie(t, n, length):
    '''Draw a pie polygon with the given

    t: Turtle
    length: side Length
    n: number of sides
    '''
    angle = 360 / n
    for i in range(n):
        triangle(t, length, angle)
        t.lt(angle)





if __name__ == '__main__':
    bob = turtle.Turtle()

    radius = 100
    bob.pu()
    bob.fd(radius)
    bob.lt(90)
    bob.pd()
    circle(bob, radius)
    turtle.mainloop()