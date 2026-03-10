from flask import Flask
from app.routes.whatsapp import whatsapp_bp
from app.services.cnpj_service import carregar_dados_iniciais # <-- Adicionado aqui

def create_app():
    app = Flask(__name__)

    # Carrega a base de dados para a memória antes de aceitar qualquer requisição
    carregar_dados_iniciais() # <-- Adicionado aqui

    # Registra o blueprint das rotas do WhatsApp
    app.register_blueprint(whatsapp_bp)

    @app.route('/', methods=['GET', 'POST'])
    def index():
        from flask import request, redirect, url_for
        if request.method == 'POST':
            # Se receber um POST na raiz, redireciona para a rota correta do WhatsApp
            return redirect(url_for('whatsapp.whatsapp_webhook'), code=307)
        return "Chatbot de WhatsApp com Twilio e Consulta de CNPJ está rodando! Certifique-se de usar a URL completa no Twilio: /whatsapp"

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)