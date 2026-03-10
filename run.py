from app.main import create_app

app = create_app()

if __name__ == "__main__":
    # O Flask rodará na porta 5000 por padrão
    app.run(debug=True, port=5000)
