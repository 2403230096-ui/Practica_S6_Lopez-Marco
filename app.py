#Sesion 06
from p5 import *
from classes.clases import *

cuadrado = None
cuadrado2 = None
color_fondo = [22, 65, 95]

def setup():
    global cuadrado, cuadrado2
    size(600,600)
    cuadrado = Cuadrado(2, "#000000",50,50,10,1,3,2,"#ffffff")
    cuadrado2 = Cuadrado(2, "#000000",50,50,100,1,2,5,"#242738")
    
def draw():
    background(*color_fondo)
    cuadrado.dibujar()
    cuadrado.desplazar_rebotar()
    cuadrado2.dibujar()
    cuadrado2.desplazar_rebotar()

run()
