# ===============================
# IMPORTA BIBLIOTECAS
# ===============================

import streamlit as st
import requests
import pandas as pd
import os


# ===============================
# CONTROLE DE ESTADO (IMPORTANTE)
# ===============================

# Guarda a previsão entre interações
if "previsao" not in st.session_state:
    st.session_state.previsao = None


# ===============================
# INTERFACE DO USUÁRIO
# ===============================

st.title("🤖 Classificador de Chamados de TI")

categoria = st.selectbox(
    "Categoria do chamado",
    ["infra", "software", "suporte"]
)

tempo = st.slider(
    "Tempo de impacto (horas)",
    0, 24, 5
)

# ===============================
# BOTÃO PARA PREVISÃO
# ===============================

if st.button("Prever prioridade"):

    url = "http://127.0.0.1:8000/prever"

    dados = {
        "categoria": categoria,
        "tempo": tempo
    }

    # Faz requisição para API
    response = requests.post(url, json=dados)

    if response.status_code == 200:
        resultado = response.json()

        # Salva no estado
        st.session_state.previsao = resultado["prioridade"]

    else:
        st.error("Erro ao chamar API")


# ===============================
# MOSTRAR RESULTADO
# ===============================

if st.session_state.previsao is not None:

    st.success(f"🎯 Prioridade prevista: {st.session_state.previsao}")

    # ===============================
    # FEEDBACK DO USUÁRIO
    # ===============================

    st.subheader("A previsão está correta?")

    correto = st.selectbox(
        "Selecione a prioridade correta:",
        ["baixa", "media", "alta"],
        key="feedback_select"
    )

    # Botão de salvar feedback
    if st.button("Salvar feedback"):

        novo_dado = pd.DataFrame([{
            "categoria": categoria,
            "tempo": tempo,
            "previsto": st.session_state.previsao,
            "correto": correto
        }])

        # ===============================
        # SALVAR NO CSV
        # ===============================

        if os.path.exists("historico.csv"):
            df = pd.read_csv("historico.csv")
            df = pd.concat([df, novo_dado], ignore_index=True)
        else:
            df = novo_dado

        df.to_csv("historico.csv", index=False)

        st.success("✅ Feedback salvo!")

        # Opcional: limpar previsão depois de salvar
        st.session_state.previsao = None


# ===============================
# MOSTRAR HISTÓRICO
# ===============================

st.subheader("📊 Histórico de previsões")

if os.path.exists("historico.csv"):
    df = pd.read_csv("historico.csv")
    st.dataframe(df)