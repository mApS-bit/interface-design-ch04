
import math
import turtle

from poligon import arc



def petal(t,radius, angle):
    for i in range(2):
        arc(t,radius, angle)
        t.lt(180.0 - angle)

def flower(t,n, radius, angle):
    step = 360.0/n
    for i in range(n):
        petal(t,radius, angle)
        t.lt(step)