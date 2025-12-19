from geometria import Rectangulo, Triangulo, Circulo

figuras = [
    Rectangulo(12, 3),
    Triangulo(3, 7, 3, 6, 7),
    Circulo(3)
]

print("INFO de las FIGURAS:")
for fig in figuras:
    print("----------------------------------------")
    print(fig.mostrarDatos())