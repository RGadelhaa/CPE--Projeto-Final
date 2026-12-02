'''
Projeto Final CPE
Universidade de Brasília - UNB
Data de inicio: 20/10/2026
Materia: Computação para Engenharia
Matricula: 262027860
Nome: Rafael Costa Gadelha
Prof: Cláudia J. B. Abbas
Projeto: Análise de Rotas Aéreas (Consulta meteorológica e comparação de rotas)
'''

from flask import Flask, render_template, request
from meteorologia import consultar_meteorologia
from rotas import origem, destinos, rotas
from analise import analisar_rota
from planilha import salvar_planilha

app = Flask(__name__)


@app.route("/") # cria a pagina inicial do projeto
def inicio():

    return render_template(
        "index.html",
        origem=origem,
        destinos=destinos
    )


@app.route("/analisar", methods=["POST"]) # pagina que realiza a analise das rotas
def analisar():

    data = request.form["data"] # recebe o valor colocado no html referente a data
    horario = request.form["horario"] # recebe o valor colocado no html referente ao horario colocado
    destino_escolhido = request.form["destino"] # recebe o valor colocado no html referente ao destino

    resultados = {}

    # for que percorre as rotas cadastradas 
    for chave, rota in rotas.items():
        #metodo item() percorre um dicionario recebendo dois valores, que no caso e a chave e aquilo que esta dentro que a rota

        # depois de comecar a percorrer e comecar a tentar achar as rotas que coincidem com o destino
        if destino_escolhido == rota["destino"] :
            
            # quando coincidirem ele vai pegar o ponto intermediario daquela rota e atribuir ela a variavel ponto
            ponto = rota["ponto_intermediario"]

            
            dados = consultar_meteorologia( # aq ele consulta os dados meteorologicos, com esses parametros adquiridso
                ponto["latitude"],
                ponto["longitude"],
                data,
                horario
            )
            
            
            
            
            # mostrar a funcao consultar metereologia




            if dados is not None: # se a função nao conseguir retornar nada, ela nao quebra tudo

                # Faz a analise dos dados recebidos
                analise = analisar_rota(dados) # usa os dados recebidos para calcular as pontuacoes
                
                
                # redireciona para o analise.py     
                
                

                resultados[chave] = { # armazena as infos da rota nesse dict resultados usando a chave para achar identificar cada rota
                    "nome": rota["nome"],  # acessa o dict rota e pega o nome da rota 
                    "destino": destinos[destino_escolhido]["nome"], # acessa o dict e acha o destino escolhido e pega o nome
                    "dados": dados,
                    "pontuacao": analise["pontuacao"],
                    "classificacao": analise["classificacao"]
                }

    
    melhor_rota = []  # cria uma lista para guardar a melhor rota

    menor_pontuacao = None # começa sem nenhuma pontuação definida

    for chave, resultado in resultados.items(): # percorre todas as rotas que foram analisadas

        pontuacao = resultado["pontuacao"] # pega a pontuação da rota atual

        if menor_pontuacao is None or pontuacao < menor_pontuacao:  # ve se e a primeira rota, se tiver vazi ne ou se encontrou uma pontuação menor

            menor_pontuacao = pontuacao # atualiza a menor pontuação
            melhor_rota = [chave] # guarda a rota com a menor pontuação

       
        elif pontuacao == menor_pontuacao:  # verifica se tem rotas iguais

            melhor_rota.append(chave) # add as rota na lista 

    
    if resultados: # precisa verificar se existem resultados

        salvar_planilha(
            resultados,
            destinos[destino_escolhido]["nome"], # envia o nome do destino escolhido
            data,
            horario,
            melhor_rota
        )

    else:
        melhor_rota = None # se nao achar nada ele deixa a variavel vazia
    
    return render_template(
        "index.html",
        origem=origem, 
        destinos=destinos, 
        resultados=resultados, 
        melhor_rota=melhor_rota, 
        destino_escolhido=destino_escolhido,
        data=data, 
        horario=horario
    )



if __name__ == "__main__":
    app.run(debug=True, port=7045) 