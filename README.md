# dashboard-operacional-remineralizacao
Desenvolvimento de dashboard operacional em Python e Power BI para monitoramento de produção agrícola, com automação de processos e geração de relatórios visuais utilizando Matplotlib e Streamlit.
# 📊 Dashboard Operacional de Remineralização

## 📌 Descrição
Este projeto consiste no desenvolvimento de um dashboard operacional em Python e Power BI para monitoramento de produção agrícola, com automação de processos e geração de relatórios visuais utilizando Matplotlib e Streamlit.

---

## 🎯 Objetivo
- Monitorar indicadores operacionais
- Automatizar geração de relatórios
- Apoiar tomada de decisão
- Criar histórico visual de operações

---

## 🧱 Tecnologias utilizadas
- Python
- Pandas
- Matplotlib
- Streamlit
- Power BI
- Windows Task Scheduler

---

## 📊 Estrutura do Dashboard

### 🔹 Indicadores (KPIs)
- Produção total e variação
- Eficiência média
- Consumo de diesel
- Amostras e notas
- Custo operacional
- Consumo de água

---

### 🔹 Visualizações
- Aplicação por fazenda (Real x Meta)
- Produção ao longo do tempo
- Eficiência operacional
- Consumo de diesel
- Custos
- Qualidade (teor por elemento)

---

## ⚙️ Automação

O projeto conta com automação completa utilizando:

- Script Python (`gerar_dashboard.py`)
- Arquivo em lote (`gerar_dashboard.bat`)
- Agendador de Tarefas do Windows

Os dashboards são gerados automaticamente e salvos em: 

historico/

Os arquivos são nomeados automaticamente com a data no formato: 

dashboard_YYYY-MM-DD.png

