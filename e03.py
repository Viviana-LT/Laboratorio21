import math;

class Figura:
   def __init__(self, dato1, dato2):
       self.dato1 = dato1
       self.dato2 = dato2
   def perimetro():
       return self.dato1
  
   def area():
       return self.dato2
  
   def mostrarDatos(self):
       return f"Perìmetro: {self.perimetro()} \nÀrea: {self.area()}\n"
  
class Rectangulo(Figura):
   def __init__(self, largo, ancho):
       self.largo = largo
       self.ancho = ancho
      
   def perimetro(self):
       return self.largo*2 + self.ancho*2
  
   def area(self):
       return self.largo*self.ancho
          
class Triangulo(Figura):
   def __init__(self, base, altura, l1, l2, l3):
       self.base = base
       self.altura = altura
       self.l1 = l1
       self.l2 = l2
       self.l3 = l3


   def perimetro(self):
       return self.l1 + self.l2 + self.l3
  
   def area(self):
       return self.base*self.altura/2


class Circulo(Figura):
   def __init__(self, radio):
       self.radio = radio


   def perimetro(self):
       return 2*self.radio*math.pi
  
   def area(self):
       return math.pi*self.radio**2

r = Rectangulo(3,7)
t = Triangulo(6,4,5,5,6)
c = Circulo(3)
print(r.mostrarDatos())
print(t.mostrarDatos())
print(c.mostrarDatos())
