# Exercício 11 - Aplicando DIP em envio de notificações 

from abc import ABC, abstractmethod

class ServicoDeNotificacao(ABC):
    @abstractmethod
    def enviar(self, mensagem):
        pass

class NotificacaoEmail(ServicoDeNotificacao):
    def enviar(self, mensagem):
        print(f"📧 Enviando E-mail: {mensagem}")

class NotificacaoSMS(ServicoDeNotificacao):
    def enviar(self, mensagem):
        print(f"📱 Enviando SMS: {mensagem}")

class NotificacaoWhatsApp(ServicoDeNotificacao):
    def enviar(self, mensagem):
        print(f"🟩 Enviando WhatsApp: {mensagem}")

class Pedido:
    def __init__(self, notificador: ServicoDeNotificacao):
        self.notificador = notificador

    def finalizar(self):
        print("Processando pagamento... baixando estoque...")
        self.notificador.enviar("Pedido finalizado com sucesso.")
        print("-" * 30)


servico_email = NotificacaoEmail()
pedido_1 = Pedido(notificador=servico_email)
pedido_1.finalizar()

servico_sms = NotificacaoSMS()
pedido_2 = Pedido(notificador=servico_sms)
pedido_2.finalizar()

servico_wpp = NotificacaoWhatsApp()
pedido_3 = Pedido(notificador=servico_wpp)
pedido_3.finalizar()