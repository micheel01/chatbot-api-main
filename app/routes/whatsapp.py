from flask import Blueprint, request
from app.services.cnpj_service import consultar_cnpj
from app.utils.twilio_response import formatar_resposta_whatsapp

whatsapp_bp = Blueprint('whatsapp', __name__)

@whatsapp_bp.route('/whatsapp', methods=['POST'])
def whatsapp_webhook():
    try:
        # Obtém a mensagem recebida do WhatsApp
        incoming_msg = request.values.get('Body', '').strip()
        print(f"Mensagem recebida: {incoming_msg}")
        
        # Verifica se a mensagem parece ser um CNPJ (apenas números ou formato CNPJ)
        cnpj_limpo = ''.join(filter(str.isdigit, incoming_msg))
        print(f"CNPJ limpo: {cnpj_limpo}")
        
        if len(cnpj_limpo) == 14:
            # Consulta o CNPJ no Excel
            dados = consultar_cnpj(cnpj_limpo)
            print(f"Dados encontrados: {dados}")
            
            if dados:
                # Formata a resposta com os dados encontrados
                resposta = f"*CNPJ Encontrado!*\n\n"
                for chave, valor in dados.items():
                    # Ignora valores nulos ou vazios na resposta
                    if valor and str(valor).lower() != 'nan':
                        resposta += f"*{chave}:* {valor}\n"
            else:
                resposta = f"Desculpe, o CNPJ *{incoming_msg}* não foi encontrado em nossa base de dados."
        else:
            resposta = "Olá! Por favor, envie um *CNPJ* (apenas números ou formatado) para que eu possa realizar a consulta."

        return formatar_resposta_whatsapp(resposta)
    except Exception as e:
        print(f"Erro no webhook: {e}")
        return formatar_resposta_whatsapp("Ocorreu um erro interno ao processar sua solicitação. Por favor, tente novamente mais tarde.")
