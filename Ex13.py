# Exercício 13 - Sistema de biblioteca com Clean Code

from datetime import date

class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor

class Aluno:
    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula

class Emprestimo:
    def __init__(self, aluno, livro):
        self.aluno = aluno
        self.livro = livro
        self.data_emprestimo = date.today()
        self.ativo = True

    def registrar_devolucao(self):
        self.ativo = False

    def formatar_dados(self):
        status = "Ativo" if self.ativo else "Devolvido"
        return f"[{status}] Data: {self.data_emprestimo} | Livro: '{self.livro.titulo}' | Aluno: {self.aluno.nome}"

class Biblioteca:
    def __init__(self):
        self.emprestimos = []

    def realizar_emprestimo(self, aluno, livro):
        novo_emprestimo = Emprestimo(aluno, livro)
        self.emprestimos.append(novo_emprestimo)
        return novo_emprestimo

    def listar_emprestimos_ativos(self):
        ativos = [emp for emp in self.emprestimos if emp.ativo]
        return ativos

    def buscar_emprestimo_por_id(self, indice):
        if 0 <= indice < len(self.emprestimos):
            return self.emprestimos[indice]
        return None

def iniciar_sistema():
    sistema = Biblioteca()
    aluno1 = Aluno("Ana", "1010")
    livro1 = Livro("Clean Code", "Robert C. Martin")
    livro2 = Livro("Python Fluente", "Luciano Ramalho")
    
    sistema.realizar_emprestimo(aluno1, livro1)
    sistema.realizar_emprestimo(aluno1, livro2)

    while True:
        print("\n" + "="*30)
        print("SISTEMA DA BIBLIOTECA")
        print("1. Listar empréstimos ativos")
        print("2. Marcar devolução de livro")
        print("3. Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("\n--- Empréstimos Ativos ---")
            ativos = sistema.listar_emprestimos_ativos()
            if not ativos:
                print("Nenhum empréstimo ativo.")
            else:
                for i, emp in enumerate(sistema.emprestimos):
                    if emp.ativo:
                        print(f"ID {i} -> {emp.formatar_dados()}")

        elif opcao == "2":
            print("\n--- Devolução de Livro ---")
            id_escolhido = input("Digite o ID do empréstimo para devolver: ")
            
            if id_escolhido.isdigit():
                id_inteiro = int(id_escolhido)
                emprestimo = sistema.buscar_emprestimo_por_id(id_inteiro)
                
                if emprestimo and emprestimo.ativo:
                    emprestimo.registrar_devolucao()
                    print(f"Sucesso: O livro '{emprestimo.livro.titulo}' foi devolvido!")
                else:
                    print("Erro: Empréstimo não encontrado ou já devolvido.")
            else:
                print("Erro: Por favor, digite um número válido.")

        elif opcao == "3":
            print("Saindo do sistema...")
            break
        
        else:
            print("Opção inválida. Tente novamente.")

iniciar_sistema()