import requests
from datetime import datetime

url = "https://script.google.com/macros/s/AKfycbxApsBbXhFPorVIrN6RHPKtsGX2ZSB_T3eInvKD-azLU9SZkXTCG3NLHvyyWp9nxz4A/exec"


def salvar_planilha(resultados, destino, data_consulta, horario_consulta, melhor_rota):

    agora = datetime.now()

    data_registro = agora.strftime("%d/%m/%Y")
    horario_registro = agora.strftime("%H:%M:%S")

    dados = {
        "data_registro": data_registro,
        "horario_registro": horario_registro,
        "destino": destino,
        "data_consulta": data_consulta,
        "horario_consulta": horario_consulta,
        "resultados": []
    }

    for chave in resultados: # percorre todas as rotas analisadas

        resultado = resultados[chave] # pega as infos da rota atual usando a chave para achar ela no dicionario resultados

        if chave in melhor_rota:
            recomendada = "Sim" 
        else:
            recomendada = "Não" 

        rota = {
            "nome": resultado["nome"],
            "pontuacao": resultado["pontuacao"],
            "classificacao": resultado["classificacao"],
            "recomendada": recomendada
        }

        dados["resultados"].append(rota)

    requests.post(url, json=dados)