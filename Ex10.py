# Exercício 10 - Aplicando ISP em dispositivos eletrônicos

from abc import ABC, abstractmethod

class DispositivoLigavel(ABC):
    @abstractmethod
    def ligar(self):
        pass

    @abstractmethod
    def desligar(self):
        pass

class DispositivoImprimivel(ABC):
    @abstractmethod
    def imprimir(self, documento):
        pass

class DispositivoEscaneavel(ABC):
    @abstractmethod
    def escanear(self):
        pass


class Lampada(DispositivoLigavel):
    def ligar(self):
        print("A lâmpada está Ligada.")

    def desligar(self):
        print("A lâmpada está Desligada.")

class ImpressoraMultifuncional(DispositivoLigavel, DispositivoImprimivel, DispositivoEscaneavel):
    def ligar(self):
        print("Multifuncional: Iniciando sistema...")

    def desligar(self):
        print("Multifuncional: Desligando...")

    def imprimir(self, documento):
        print(f"Multifuncional: Imprimindo o documento '{documento}'...")

    def escanear(self):
        print("Multifuncional: Escaneando o documento para PDF...")
        return "documento_escaneado.pdf"

minha_lampada = Lampada()
minha_lampada.ligar()

minha_multifuncional = ImpressoraMultifuncional()
minha_multifuncional.ligar()
minha_multifuncional.imprimir("relatorio_financeiro.pdf")
minha_multifuncional.escanear()