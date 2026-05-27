# Exercício 7 - Aplicando OCP em cálculo de desconto

class DescontoBasico:
    def calcular(self, valor):
        return valor * 0.05

class DescontoIntermediario:
    def calcular(self, valor):
        return valor * 0.10

class DescontoPremium:
    def calcular(self, valor):
        return valor * 0.15

def calcular_desconto(regra_desconto, valor):
    return regra_desconto.calcular(valor)


valor_compra = 200

desconto_cliente_basico = calcular_desconto(DescontoBasico(), valor_compra)
desconto_cliente_intermediario = calcular_desconto(DescontoIntermediario(), valor_compra)
desconto_cliente_premium = calcular_desconto(DescontoPremium(), valor_compra)

print(f"Desconto Básico: {desconto_cliente_basico}")
print(f"Desconto Intermediário: {desconto_cliente_intermediario}")
print(f"Desconto Premium: {desconto_cliente_premium}")