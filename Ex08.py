# Exercício 8 - Aplicando LSP em formas geométricas 

from abc import ABC, abstractmethod
import math

class FormaGeometrica(ABC):
    @abstractmethod
    def calcular_area(self):
        pass

class Retangulo(FormaGeometrica):
    def __init__(self, largura, altura):
        self.largura = largura
        self.altura = altura

    def calcular_area(self):
        return self.largura * self.altura

class Quadrado(FormaGeometrica):
    def __init__(self, lado):
        self.lado = lado

    def calcular_area(self):
        return self.lado * self.lado

class Circulo(FormaGeometrica):
    def __init__(self, raio):
        self.raio = raio

    def calcular_area(self):
        return math.pi * (self.raio ** 2)

def exibir_areas(lista_de_formas):
    for forma in lista_de_formas:
        area = forma.calcular_area()
        print(f"Área calculada: {area:.2f}")

formas = [
    Retangulo(largura=10, altura=5),
    Quadrado(lado=4),
    Circulo(raio=3)
]

exibir_areas(formas)