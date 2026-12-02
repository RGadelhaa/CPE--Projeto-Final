#2
import requests #api de requisicoes para as api's


def consultar_meteorologia(latitude, longitude, data, horario): # funcao consultar com os argumentos definido no main

    url = "https://api.open-meteo.com/v1/forecast" # url da api publica

    parametros = { # e criado um dict como todas infos nesse formato, pois e nessa forma que os datasheets da api indicam
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m,relative_humidity_2m,precipitation,wind_speed_10m,wind_gusts_10m,cloud_cover", 
        # na api, esse hourly indica que estamos pegando dados por hora, essencial para o metodo de previsao
        # wind gusts sao as rajadas de vento, turbulencias sao por sua causa
        "timezone": "America/Sao_Paulo",
        "forecast_days": 16 # periodo que a api consegue prever, em dias
    }

    resposta = requests.get(url, params=parametros)
    dados = resposta.json()

    horarios = dados["hourly"]["time"]
    # essa linha acessa os horarios disponiveis na resposta da api e guarda a lista na variável horarios
    
    horario_escolhido = data + "T" + horario #  de separar data e hora de acordo com oq os datsheets da api pedem

    if horario_escolhido in horarios: # essa linha acessa os horários disponíveis na resposta da API e armazena a lista na variável horarios

        # a api possui certos horarios de previsao, entao se a hora escolhida bater com as datas possiveis disponibilizadas pela api, a consulta e realizada
        indice = horarios.index(horario_escolhido) # como o index a getne encontra a posição do horário na lista.
        

        previsao = {}

        for chave in dados["hourly"]: # percorre as chaves dos dados meteorológicos.

            if chave != "time":  # significa que queremos todas as informações menos a lista de horários, pq pegamos separados.
                                
                previsao[chave] = dados["hourly"][chave][indice]
                # Para cada variável, usamos o índice que encontramos antes para pegar o valor correspondente o horário escolhido.

        return previsao