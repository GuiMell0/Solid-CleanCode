# Exercício 6 - Aplicando SRP em sistema de relatório

class GerarDados:
    def gerar(self):
        return ["Produto A", "Produto B", "Produto C"]

class FormatadorDeRelatorio:
    def formatar(self, dados):
        return "\n".join(dados)

class ArmazenamentoDeArquivo:
    def salvar(self, conteudo, nome_arquivo="relatorio.txt"):
        with open(nome_arquivo, "w") as arquivo:
            arquivo.write(conteudo)


gerador = GerarDados()
formatador = FormatadorDeRelatorio()
armazenamento = ArmazenamentoDeArquivo()

dados_brutos = gerador.gerar()

dados_formatados = formatador.formatar(dados_brutos)

armazenamento.salvar(dados_formatados)