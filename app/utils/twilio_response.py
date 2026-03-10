from twilio.twiml.messaging_response import MessagingResponse

def formatar_resposta_whatsapp(mensagem):
    """
    Cria uma resposta formatada para o Twilio WhatsApp.
    """
    response = MessagingResponse()
    response.message(mensagem)
    return str(response)
