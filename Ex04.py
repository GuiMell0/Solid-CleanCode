# Exercício 4 - Evitando números mágicos 

valor_minimo_frete_gratis = 200
valor_frete_padrao = 25

def calcular_frete(valor_compra):
    if valor_compra >= valor_minimo_frete_gratis:
        return 0
    return valor_frete_padrao

valor_compra = 150
frete = calcular_frete(valor_compra)
print("Valor da compra:", valor_compra)
print("Valor do frete:", frete)
