# Exercício 9 - Evitando violação do LSP

class Ave:
    def comer(self):
        print("A ave está comendo.")

class AveVoadora(Ave):
    def voar(self):
        pass

class AveNadadora(Ave):
    def nadar(self):
        pass

class Gaviao(AveVoadora):
    def voar(self):
        print("O gavião está voando alto.")

class Pinguim(AveNadadora):
    def nadar(self):
        print("O pinguim está nadando nas águas geladas.")

def iniciar_voo_das_aves(aves_voadoras):
    for ave in aves_voadoras:
        ave.voar()

def inciar_nado_das_aves(aves_nadadoras):
    for ave in aves_nadadoras:
        ave.nadar()

meu_gaviao = Gaviao()
meu_pinguim = Pinguim()

lista_de_nadadores = [meu_pinguim]
lista_de_voadoras = [meu_gaviao]
iniciar_voo_das_aves(lista_de_voadoras)
inciar_nado_das_aves(lista_de_nadadores)

