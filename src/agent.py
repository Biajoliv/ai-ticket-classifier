# Carrega o modelo treinado
import joblib

modelo = joblib.load("modelo.pkl")


# ===============================
# FUNÇÃO DO AGENTE
# ===============================

def prever_prioridade(categoria, tempo):
    """
    Essa função representa o AGENTE DE IA.
    Ela recebe dados, processa e toma uma decisão.
    """

    # Mapeamento da categoria para número (igual ao treino)
    mapa_categoria = {
        "infra": 0,
        "software": 1,
        "suporte": 2
    }

    # Converte entrada do usuário para formato numérico
    categoria_num = mapa_categoria[categoria]

    # O modelo espera uma lista de listas (formato de matriz)
    dados = [[categoria_num, tempo]]

    # O modelo faz a previsão
    resultado = modelo.predict(dados)[0]

    # Converte o resultado numérico de volta para texto
    mapa_prioridade = {
        0: "baixa",
        1: "media",
        2: "alta"
    }

    return mapa_prioridade[resultado]