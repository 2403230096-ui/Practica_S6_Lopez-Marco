from p5 import *

class Borde:
    def __init__(self, grosor, color):
        self.grosor = grosor
        self.color = color
    
    def __str__(self):
        return f"Borde (grosor=[{self.grosor}, color={self.color}])"
            

class Dimension:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def __str__(self):
        return f"Dimension(width={self.width}, height={self.height})"

class Posicion:
    def __init__(self, coord_x, coord_y):
        self.coord_x = coord_x
        self.coord_y = coord_y
    
    def __str__(self):
        return f"Posicion(x={self.coord_x}, y={self.coord_y})"

class Velocidad:
    def __init__(self, vel_x, vel_y):
        self.vel_x = vel_x
        self.vel_y = vel_y

    def __str__(self):
        return f"Velocidad(vel_x={self.vel_x}, vel_y={self.vel_y})"

class Cuadrado:
    def __init__(self, borde_grosor, borde_color, width, height, x, y,vel_x, vel_y, relleno):
        self.borde = Borde(borde_grosor, borde_color)
        self.dimension = Dimension(width, height)
        self.posicion = Posicion(x, y)
        self.velocidad = Velocidad(vel_x, vel_y)
        self.color_relleno = relleno

    def __str__(self):
        return (f"Cuadrado(\n"
                f"  {self.borde},\n"
                f"  {self.dimension},\n"
                f"  {self.posicion},\n"
                f"  {self.velocidad},\n"
                f"  relleno={self.color_relleno}\n"
                f")")
    
    def dibujar(self):
        stroke_weight(self.borde.grosor)
        stroke(self.borde.color)
        fill(self.color_relleno)
        rect(self.posicion.coord_x, self.posicion.coord_y, self.dimension.width, self.dimension.height)

    def desplazar_rebotar(self):
        self.posicion.coord_x += self.velocidad.vel_x
        self.posicion.coord_y += self.velocidad.vel_y

        if (self.posicion.coord_x + self.dimension.width) >= 600:
            self.velocidad.vel_x *= -1
        if (self.posicion.coord_y + self.dimension.height) >= 600:
            self.velocidad.vel_y *= -1
        if (self.posicion.coord_x) <= 0:
            self.velocidad.vel_x *= -1
        if (self.posicion.coord_y) <= 0:
            self.velocidad.vel_y *= -1
    
if __name__ == "__main__":
    c = Cuadrado(3, "#153260", 50, 50, 10, 10, 3, 3, "#ffffff")
    print(c)