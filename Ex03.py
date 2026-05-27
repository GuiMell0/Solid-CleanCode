# Exercício 3 - Função com responsabilidade única

def calcular_desconto(valor):
    if valor > 100:
        return valor * 0.1
    else:
        return 0

def calcular_valor_final(valor, desconto):
    return valor - desconto

def exibir_dados_pedido(nome_cliente, valor, valor_final):
    print("Cliente:", nome_cliente)
    print("Valor:", valor)
    print("Valor final:", valor_final)

def processar_pedido(nome_cliente, valor):
    desconto = calcular_desconto(valor)
    valor_final = calcular_valor_final(valor, desconto)
    exibir_dados_pedido(nome_cliente, valor, valor_final)