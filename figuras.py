import math

def rectangulo(base, altura):
        area = base * altura
        perimetro = 2 * (base + altura)
        return area, perimetro

def triangulo(a,b):
        area= (a*b)/2
        c= math.sqrt(a**2+b**2)
        perimetro= a+b+c
        return area, perimetro

def circulo (radio):
       area = 2*3.1416*(radio**2)
       perimetro= 3.1416*radio*2
       return area , perimetro 


