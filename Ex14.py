# Exercício 14 - Refatorando sistema de pagamento 

from abc import ABC, abstractmethod

class FormaDePagamento(ABC):
    @abstractmethod
    def realizar_pagamento(self, valor: float):
        pass

class PagamentoCartao(FormaDePagamento):
    def realizar_pagamento(self, valor: float):
        print(f"Pagamento de R$ {valor:.2f} realizado no cartão.")

class PagamentoPix(FormaDePagamento):
    def realizar_pagamento(self, valor: float):
        print(f"Pagamento de R$ {valor:.2f} realizado via Pix.")

class PagamentoBoleto(FormaDePagamento):
    def realizar_pagamento(self, valor: float):
        print(f"Boleto gerado no valor de R$ {valor:.2f}.")

class ProcessadorDePagamento:
    def processar(self, forma_pagamento: FormaDePagamento, valor: float):
        print("\nIniciando transação segura...")
        forma_pagamento.realizar_pagamento(valor)
        print("-" * 35)

def iniciar_terminal_de_vendas():
    processador = ProcessadorDePagamento()

    opcoes_pagamento = {
        "1": PagamentoCartao(),
        "2": PagamentoPix(),
        "3": PagamentoBoleto()
    }

    while True:
        print("\n" + "="*30)
        print("=== TERMINAL DE CAIXA ===")
        print("="*30)
        
        valor_input = input("Digite o valor da compra (ou 'sair' para encerrar o expediente): R$ ")

        if valor_input.strip().lower() == 'sair':
            print("Encerrando o sistema...")
            break

        try:
            valor = float(valor_input)
        except ValueError:
            print("Erro: Por favor, digite um valor numérico válido.")
            continue

        while True:
            print("\nSelecione a forma de pagamento:")
            print("1 - Cartão (Crédito/Débito)")
            print("2 - Pix")
            print("3 - Boleto Bancário")
            print("0 - Cancelar e voltar ao início")

            escolha = input("Opção: ")

            if escolha == "0":
                print("Pagamento cancelado pelo operador.")
                break

            forma_escolhida = opcoes_pagamento.get(escolha)

            if forma_escolhida:
                processador.processar(forma_escolhida, valor)
                print("Venda finalizada com sucesso!")
                break 
            else:
                print("Opção inválida. Por favor, escolha uma forma de pagamento disponível.")


iniciar_terminal_de_vendas()