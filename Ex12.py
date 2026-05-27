# Exercício 12 - Refatorando um cadastro de produtos

class Produto:
    def __init__(self, nome, preco, categoria, quantidade_estoque):
        self.nome = nome
        self.preco = preco
        self.categoria = categoria
        self.quantidade_estoque = quantidade_estoque

    def calcular_valor_total(self):
        return self.preco * self.quantidade_estoque

    def formatar_dados(self):
        return f"{self.nome} ({self.categoria}) - R$ {self.preco:.2f} | Estoque: {self.quantidade_estoque} unidades."

class GerenciadorDeEstoque:
    def __init__(self):
        self.produtos = []

    def cadastrar(self, produto):
        self.produtos.append(produto)
        print(f"✅ Produto '{produto.nome}' cadastrado com sucesso!")

    def listar_produtos(self):
        print("\n--- Lista de Produtos em Estoque ---")
        if not self.produtos:
            print("Nenhum produto cadastrado.")
            return
        
        for produto in self.produtos:
            print(produto.formatar_dados())
        print("-" * 30)

    def calcular_valor_total_estoque(self):
        total = sum(produto.calcular_valor_total() for produto in self.produtos)
        return total


meu_estoque = GerenciadorDeEstoque()

produto_1 = Produto("Notebook Dell", 4500.00, "Eletrônicos", 10)
produto_2 = Produto("Mouse Sem Fio", 150.00, "Eletrônicos", 50)
produto_3 = Produto("Cadeira Gamer", 1200.00, "Móveis", 5)

meu_estoque.cadastrar(produto_1)
meu_estoque.cadastrar(produto_2)
meu_estoque.cadastrar(produto_3)

meu_estoque.listar_produtos()

valor_total = meu_estoque.calcular_valor_total_estoque()
print(f"Valor total imobilizado em estoque: R$ {valor_total:.2f}\n")