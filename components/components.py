from fasthtml.common import Form, Input, Button, Ul, Li, A

def gera_formulario():
    formulario = Form(
        Input(type="text", name="tarefa", placeholder="Ensira a tarefa a ser adicionada..."),
        Button("Enviar"),
        method="post",
        action="/adicionar_tarefa",
        hx_post="/adicionar_tarefa",
        hx_target="#lista-tarefas",
        hx_swap="outerHTML"
    )
    return formulario

def gerar_lista_tarefas(lista_tarefas):
    #Transformando uma lista em LI para apresentar a lista na pagina
    '''
        href com o "f" e com o indice {i} + o enumerate, servem para percorrer o indice de cada item da lista
        hx_get= - para atualizar somente o html especifico sem atualizar a pagina inteira.
    '''
    lista_itens = [Li(tarefa, " - ", A("Excluir", hx_get=f"/deletar/{i}", hx_target="#lista-tarefas", hx_swap="outerHTML")) for i, tarefa in enumerate(lista_tarefas)]
    lista = Ul(
        *lista_itens, id="lista-tarefas"
    )
    return lista