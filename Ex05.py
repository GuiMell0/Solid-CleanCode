# Exercício 5 - Melhorando uma classe com muitos atributos soltos 

class Cliente:
    def __init__(self, nome, email, telefone, cpf):
        self.nome = nome
        self.email = email
        self.telefone = telefone
        self.cpf = cpf

    def exibir_dados(self):
        print(f"Nome: {self.nome}")
        print(f"E-mail: {self.email}")
        print(f"Telefone: {self.telefone}")
        print(f"CPF: {self.cpf}")
        print("-" * 30)


cliente_1 = Cliente("Ana Silva", "ana@email.com", "11999999999", "111.222.333-44")
cliente_2 = Cliente("Carlos Souza", "carlos@email.com", "21888888888", "555.666.777-88")

cliente_1.exibir_dados()
cliente_2.exibir_dados()