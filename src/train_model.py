# ===============================
# IMPORTA BIBLIOTECAS
# ===============================

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import joblib
import os


# ===============================
# DEFINIR CAMINHOS
# ===============================

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

csv_path = os.path.join(BASE_DIR, "data", "tickets.csv")
modelo_path = os.path.join(BASE_DIR, "modelo.pkl")
historico_path = os.path.join(BASE_DIR, "historico.csv")


# ===============================
# 1. CARREGAMENTO DOS DADOS
# ===============================

df = pd.read_csv(csv_path)

print("📊 Dados originais:")
print(df)


# ===============================
# 2. PRÉ-PROCESSAMENTO
# ===============================

df["categoria"] = df["categoria"].map({
    "infra": 0,
    "software": 1,
    "suporte": 2
})

df["prioridade"] = df["prioridade"].map({
    "baixa": 0,
    "media": 1,
    "alta": 2
})


# ===============================
# 3. FEATURES E TARGET (BASE)
# ===============================

X = df[["categoria", "tempo"]]
y = df["prioridade"]


# ===============================
# 4. INCLUIR HISTÓRICO (FEEDBACK)
# ===============================

if os.path.exists(historico_path):

    print("\n📥 Adicionando dados do histórico...")

    df_hist = pd.read_csv(historico_path)

    df_hist["categoria"] = df_hist["categoria"].map({
        "infra": 0,
        "software": 1,
        "suporte": 2
    })

    df_hist["correto"] = df_hist["correto"].map({
        "baixa": 0,
        "media": 1,
        "alta": 2
    })

    X_hist = df_hist[["categoria", "tempo"]]
    y_hist = df_hist["correto"]

    # junta com dados originais
    X = pd.concat([X, X_hist], ignore_index=True)
    y = pd.concat([y, y_hist], ignore_index=True)

    print("✅ Histórico incorporado!")


# ===============================
# 5. DIVISÃO TREINO / TESTE
# ===============================

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)


# ===============================
# 6. TREINAMENTO DO MODELO
# ===============================

modelo = DecisionTreeClassifier()

modelo.fit(X_train, y_train)


# ===============================
# 7. AVALIAÇÃO DO MODELO
# ===============================

y_pred = modelo.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print(f"\n🎯 Acurácia: {accuracy:.2f}")

print("\n📊 Relatório de classificação:")
print(classification_report(y_test, y_pred))


# ===============================
# 8. SALVAR MODELO
# ===============================

joblib.dump(modelo, modelo_path)

print("\n💾 Modelo salvo com sucesso!")