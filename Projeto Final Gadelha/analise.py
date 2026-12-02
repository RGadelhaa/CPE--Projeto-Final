#3
def analisar_rota(dados):

    pontuacao = 0
   
    # puxa o argumento do json dos dados la do metereologia
    
    
    if dados["precipitation"] > 5:
        pontuacao = pontuacao + 1

    if dados["wind_speed_10m"] > 30:
        pontuacao = pontuacao + 1

    if dados["wind_gusts_10m"] > 40:
        pontuacao = pontuacao + 1

    if dados["cloud_cover"] > 80:
        pontuacao = pontuacao + 1

    if dados["temperature_2m"] > 35:
        pontuacao = pontuacao + 1

    if dados["relative_humidity_2m"] > 90:
        pontuacao = pontuacao + 1

    if pontuacao <= 1:
        classificacao = "Favoravel"

    elif pontuacao <= 3:
        classificacao = "Moderada"

    else:
        classificacao = "Desfavoravel"

    return {
        "pontuacao": pontuacao,
        "classificacao": classificacao
    }
