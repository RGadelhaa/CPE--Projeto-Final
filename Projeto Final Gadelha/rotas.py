# usando dict de dict para nao perder a propriedade de busca por chave

origem = {
    "nome": "Brasilia (BSB)",
    "latitude": -15.78,
    "longitude": -47.93
}

destinos = {
    "gru": {
        "nome": "Guarulhos (GRU)",
        "latitude": -23.43,
        "longitude": -46.47
    },

    "gig": {
        "nome": "Rio de Janeiro (GIG)",
        "latitude": -22.81,
        "longitude": -43.25
    },

    "cnf": {
        "nome": "Belo Horizonte (CNF)",
        "latitude": -19.63,
        "longitude": -43.97
    },

    "ssa": {
        "nome": "Salvador (SSA)",
        "latitude": -12.91,
        "longitude": -38.33
    },

    "rec": {
        "nome": "Recife (REC)",
        "latitude": -8.13,
        "longitude": -34.92
    },

    "for": {
        "nome": "Fortaleza (FOR)",
        "latitude": -3.78,
        "longitude": -38.53
    },

    "poa": {
        "nome": "Porto Alegre (POA)",
        "latitude": -29.99,
        "longitude": -51.17
    },

    "cwb": {
        "nome": "Curitiba (CWB)",
        "latitude": -25.53,
        "longitude": -49.17
    },

    "bel": {
        "nome": "Belem (BEL)",
        "latitude": -1.38,
        "longitude": -48.48
    },

    "mao": {
        "nome": "Manaus (MAO)",
        "latitude": -3.04,
        "longitude": -60.05
    }
}

rotas = {

    "rota1": {
        "nome": "Rota 1 (SP)",
        "destino": "gru",
        "ponto_intermediario": {
            "nome": "Ponto A",
            "latitude": -18.28,
            "longitude": -47.33
        }
    },

    "rota2": {
        "nome": "Rota 2 (SP)",
        "destino": "gru",
        "ponto_intermediario": {
            "nome": "Ponto B",
            "latitude": -19.61,
            "longitude": -47.20
        }
    },

    "rota3": {
        "nome": "Rota 3 (SP)",
        "destino": "gru",
        "ponto_intermediario": {
            "nome": "Ponto C",
            "latitude": -20.93,
            "longitude": -47.07
        }
    },

    "rota4": {
        "nome": "Rota 1 (RJ)",
        "destino": "gig",
        "ponto_intermediario": {
            "nome": "Ponto D",
            "latitude": -18.03,
            "longitude": -46.28
        }
    },

    "rota5": {
        "nome": "Rota 2 (RJ)",
        "destino": "gig",
        "ponto_intermediario": {
            "nome": "Ponto E",
            "latitude": -19.29,
            "longitude": -45.59
        }
    },

    "rota6": {
        "nome": "Rota 3 (RJ)",
        "destino": "gig",
        "ponto_intermediario": {
            "nome": "Ponto F",
            "latitude": -20.56,
            "longitude": -44.90
        }
    },

    "rota7": {
        "nome": "Rota 1 (BH)",
        "destino": "cnf",
        "ponto_intermediario": {
            "nome": "Ponto G",
            "latitude": -16.96,
            "longitude": -46.54
        }
    },

    "rota8": {
        "nome": "Rota 2 (BH)",
        "destino": "cnf",
        "ponto_intermediario": {
            "nome": "Ponto H",
            "latitude": -17.70,
            "longitude": -45.95
        }
    },

    "rota9": {
        "nome": "Rota 3 (BH)",
        "destino": "cnf",
        "ponto_intermediario": {
            "nome": "Ponto I",
            "latitude": -18.45,
            "longitude": -45.36
        }
    },

    "rota10": {
        "nome": "Rota 1 (SSA)",
        "destino": "ssa",
        "ponto_intermediario": {
            "nome": "Ponto J",
            "latitude": -14.72,
            "longitude": -44.80
        }
    },

    "rota11": {
        "nome": "Rota 2 (SSA)",
        "destino": "ssa",
        "ponto_intermediario": {
            "nome": "Ponto K",
            "latitude": -14.34,
            "longitude": -43.13
        }
    },

    "rota12": {
        "nome": "Rota 3 (SSA)",
        "destino": "ssa",
        "ponto_intermediario": {
            "nome": "Ponto L",
            "latitude": -13.97,
            "longitude": -41.46
        }
    }, 

    "rota13": {
        "nome": "Rota 1 (REC)",
        "destino": "rec",
        "ponto_intermediario": {
            "nome": "Ponto M",
            "latitude": -13.15,
            "longitude": -43.70
        }
    },

    "rota14": {
        "nome": "Rota 2 (REC)",
        "destino": "rec",
        "ponto_intermediario": {
            "nome": "Ponto N",
            "latitude": -11.96,
            "longitude": -41.42
        }
    },

    "rota15": {
        "nome": "Rota 3 (REC)",
        "destino": "rec",
        "ponto_intermediario": {
            "nome": "Ponto O",
            "latitude": -10.76,
            "longitude": -39.15
        }
    },

    "rota16": {
        "nome": "Rota 1 (FOR)",
        "destino": "for",
        "ponto_intermediario": {
            "nome": "Ponto P",
            "latitude": -11.74,
            "longitude": -44.92
        }
    },

    "rota17": {
        "nome": "Rota 2 (FOR)",
        "destino": "for",
        "ponto_intermediario": {
            "nome": "Ponto Q",
            "latitude": -9.78,
            "longitude": -43.23
        }
    },

    "rota18": {
        "nome": "Rota 3 (FOR)",
        "destino": "for",
        "ponto_intermediario": {
            "nome": "Ponto R",
            "latitude": -7.82,
            "longitude": -41.54
        }
    },

    "rota19": {
        "nome": "Rota 1 (POA)",
        "destino": "poa",
        "ponto_intermediario": {
            "nome": "Ponto S",
            "latitude": -20.50,
            "longitude": -48.88
        }
    },

    "rota20": {
        "nome": "Rota 2 (POA)",
        "destino": "poa",
        "ponto_intermediario": {
            "nome": "Ponto T",
            "latitude": -22.88,
            "longitude": -49.55
        }
    },

    "rota21": {
        "nome": "Rota 3 (POA)",
        "destino": "poa",
        "ponto_intermediario": {
            "nome": "Ponto U",
            "latitude": -25.27,
            "longitude": -50.22
        }
    },

    "rota22": {
        "nome": "Rota 1 (CWB)",
        "destino": "cwb",
        "ponto_intermediario": {
            "nome": "Ponto V",
            "latitude": -19.01,
            "longitude": -48.22
        }
    },

    "rota23": {
        "nome": "Rota 2 (CWB)",
        "destino": "cwb",
        "ponto_intermediario": {
            "nome": "Ponto W",
            "latitude": -20.66,
            "longitude": -48.55
        }
    },

    "rota24": {
        "nome": "Rota 3 (CWB)",
        "destino": "cwb",
        "ponto_intermediario": {
            "nome": "Ponto X",
            "latitude": -22.30,
            "longitude": -48.88
        }
    },

    "rota25": {
        "nome": "Rota 1 (BEL)",
        "destino": "bel",
        "ponto_intermediario": {
            "nome": "Ponto Y",
            "latitude": -11.03,
            "longitude": -48.23
        }
    },

    "rota26": {
        "nome": "Rota 2 (BEL)",
        "destino": "bel",
        "ponto_intermediario": {
            "nome": "Ponto Z",
            "latitude": -8.58,
            "longitude": -48.20
        }
    },

    "rota27": {
        "nome": "Rota 3 (BEL)",
        "destino": "bel",
        "ponto_intermediario": {
            "nome": "Ponto AA",
            "latitude": -6.13,
            "longitude": -48.18
        }
    },

    "rota28": {
        "nome": "Rota 1 (MAO)",
        "destino": "mao",
        "ponto_intermediario": {
            "nome": "Ponto AB",
            "latitude": -11.66,
            "longitude": -52.02
        }
    },

    "rota29": {
        "nome": "Rota 2 (MAO)",
        "destino": "mao",
        "ponto_intermediario": {
            "nome": "Ponto AC",
            "latitude": -9.41,
            "longitude": -53.99
        }
    },

    "rota30": {
        "nome": "Rota 3 (MAO)",
        "destino": "mao",
        "ponto_intermediario": {
            "nome": "Ponto AD",
            "latitude": -7.16,
            "longitude": -55.96
        }
    }

}
