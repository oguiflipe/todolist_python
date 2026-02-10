
#importando fasthtml para a criação das páginas
from fasthtml.common import fast_app, serve, Titled, RedirectResponse
#importando os components {Sempre bom adicionar o arquivo __init__.py vazio para não ter problema com a importanção}
from components.components import gera_formulario, gerar_lista_tarefas


# Criando o app e as rotas.
app, routes = fast_app()

# Lista vazia para armazenar as tarefas adicionadas
lista_tarefas = []

#Rota inicial da aplicação.
@routes("/")
def homepage():
    #retornando o formulario dos components
    formulario = gera_formulario()

    #apresentando a tarefa adicionada na pagina
    elemento_lista_tarefas = gerar_lista_tarefas(lista_tarefas)

    #Titled para gerar a página sempre com um titulo e quantos itens quiser.
    return Titled("Lista de tarefas", formulario, elemento_lista_tarefas)

#Criando a rota para apresentar as tarefas na aplicação
@routes("/adicionar_tarefa", methods=["post"])
def adicionar_tarefa(tarefa: str):
    #verificando se existe uma tarefa adicionada na lista
    if tarefa:
        lista_tarefas.append(tarefa)

    #Retornar com a lista atualizada para o front
    return gerar_lista_tarefas(lista_tarefas)

#Criando a função para deletar os itens da lista
@routes("/deletar/{i}")
def deletar(i: int):
    if len(lista_tarefas) > i:
        lista_tarefas.pop(i)
    #Retornar com a lista atualizada para o front
    return gerar_lista_tarefas(lista_tarefas)


#Criando o servidor 
serve()