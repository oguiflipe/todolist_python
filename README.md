##### Construindo um site com FAST_HTML

## Instalar o Python


## Criar um ambiente virtual isolado

1 - Criar o ambiente virtual:
        python3 -m venv .venv

2 - Ativar o ambiente virtual em Windows:
        .venv\Scripts\Activate

3 - Ativar o ambiente virtual em MAC/LINUX:
        source .venv/bin/activate

4 - Criar um arquivo chamado requirements.txt e adicionar os pacotes necessários
        python-fasthtml==0.12.41

        
5 - Instalar as bibliotecas necessárias
        pip install -r requirements


### ==== Saindo de uma venv
    Comando:
        .venv\Scripts\deactivate



### ==== Executando o app local.
    Comando:
        streamlit run app.py(nome do arquivo)