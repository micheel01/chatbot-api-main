import pandas as pd
from app.config import Config

# Variável global para segurar os dados na memória RAM
_df_cnpjs = None

def carregar_dados_iniciais():
    """
    Carrega o Excel para a memória e já deixa a coluna de busca limpa.
    """
    global _df_cnpjs
    try:
        print("Carregando base de CNPJs do Excel para a memória...")
        
        # MUDANÇA 1: Forçamos o Pandas a ler todas as colunas como texto (dtype=str)
        df = pd.read_excel(Config.EXCEL_FILE_PATH, dtype=str)
        
        # MUDANÇA 2: Removemos um possível ".0" no final antes de limpar o resto
        df['CNPJ_LIMPO'] = df['CNPJ'].astype(str).str.replace(r'\.0$', '', regex=True)
        
        # Limpeza normal: tira pontuações e zeros à esquerda
        df['CNPJ_LIMPO'] = df['CNPJ_LIMPO'].str.replace(r'\D', '', regex=True)
        df['CNPJ_BUSCA'] = df['CNPJ_LIMPO'].str.lstrip('0')
        
        _df_cnpjs = df
        print(f"Base carregada com sucesso! {len(_df_cnpjs)} registros prontos.")
        
        # MUDANÇA 3: Imprimimos os 3 primeiros CNPJs como o bot os vê, só para termos a certeza!
        print("Exemplo de como os CNPJs ficaram na memória para busca:")
        print(_df_cnpjs['CNPJ_BUSCA'].head(3).tolist())
        
    except Exception as e:
        print(f"Erro fatal ao carregar o Excel na inicialização: {e}")
        _df_cnpjs = pd.DataFrame()

def consultar_cnpj(cnpj_desejado):
    """
    Consulta um CNPJ diretamente na memória (DataFrame pré-carregado).
    """
    global _df_cnpjs
    
    # Prevenção: se por algum motivo a base não carregou
    if _df_cnpjs is None or _df_cnpjs.empty:
        print("Atenção: A base de dados está vazia ou não foi carregada.")
        return None
        
    try:
        # Limpa o CNPJ que chegou do WhatsApp e tira os zeros à esquerda
        cnpj_limpo = ''.join(filter(str.isdigit, str(cnpj_desejado)))
        cnpj_busca = cnpj_limpo.lstrip('0')
        
        # Busca ultra-rápida na memória (comparação direta)
        resultado = _df_cnpjs[_df_cnpjs['CNPJ_BUSCA'] == cnpj_busca]
        
        if not resultado.empty:
            # Pega o primeiro resultado, remove as colunas auxiliares de busca e converte pra dicionário
            dados = resultado.drop(columns=['CNPJ_LIMPO', 'CNPJ_BUSCA']).iloc[0].to_dict()
            return dados
            
        return None
    except Exception as e:
        print(f"Erro ao consultar CNPJ na memória: {e}")
        return None