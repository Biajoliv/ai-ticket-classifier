## AI Ticket Classifier 🖥️

Aplicação de Inteligência Artificial para classificação automática de prioridade de chamados de TI.

## Objetivo

Este projeto tem como objetivo simular um cenário real de suporte técnico, onde chamados são classificados automaticamente com base em:

* Categoria do problema
* Tempo de impacto

A solução utiliza Machine Learning para prever a prioridade do chamado, auxiliando na tomada de decisão.

---

## Tecnologias utilizadas

* Python
* Scikit-learn
* Pandas
* Streamlit
* Joblib

---

## Como funciona

O sistema segue o fluxo:

1. O usuário insere os dados do chamado (categoria e tempo)
2. O modelo de Machine Learning realiza a previsão
3. O sistema retorna a prioridade estimada
4. O usuário pode fornecer feedback (correção)
5. O feedback é armazenado para melhoria contínua do modelo

---

## Pipeline de Machine Learning

* Coleta de dados (CSV)
* Pré-processamento
* Treinamento do modelo (Decision Tree)
* Avaliação com métricas (accuracy e classification report)
* Persistência do modelo (`modelo.pkl`)
* Aprendizado contínuo com feedback do usuário

---

## Métricas

O modelo é avaliado utilizando:

* Accuracy (acurácia)
* Classification Report (precision, recall, f1-score)

---

## Interface

A interface foi construída com Streamlit, permitindo:

* Entrada de dados interativa
* Visualização da previsão
* Registro de feedback do usuário
* Histórico das previsões

---

## Estrutura do projeto

```
ai-ticket-classifier/
│
├── app_streamlit.py
├── modelo.pkl
├── requirements.txt
├── README.md
│
├── src/
│   ├── train_model.py
│   └── agent.py
│
├── app/
│   └── api.py
│
├── data/
│   └── tickets.csv
```

---

## ▶️ Como executar o projeto

### 1. Clonar o repositório

```
git clone https://github.com/seu-usuario/ai-ticket-classifier.git
```

### 2. Criar ambiente virtual

```
python -m venv venv
```

### 3. Ativar ambiente

Windows:

```
venv\Scripts\activate
```

### 4. Instalar dependências

```
pip install -r requirements.txt
```

### 5. Rodar aplicação

```
streamlit run app_streamlit.py
```

---

## Aprendizados

Este projeto permitiu desenvolver conhecimentos em:

* Machine Learning aplicado
* Estruturação de projetos de dados
* Criação de APIs com FastAPI
* Construção de interfaces com Streamlit
* Integração entre sistemas
* Boas práticas de versionamento com Git

---

## Próximos passos

* Deploy da aplicação
* Melhoria do modelo (Random Forest)
* Uso de dados reais
* Monitoramento de performance
* Evolução para arquitetura com API em produção

---

## Autora

Bianca Jesus de Oliveira

---
