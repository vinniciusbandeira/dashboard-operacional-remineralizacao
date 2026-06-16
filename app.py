import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import unicodedata

st.set_page_config(page_title="Dashboard REMIN", layout="wide")

# =========================
# CSS FINAL (CARDS CORRIGIDOS)
# =========================
st.markdown("""
<style>

body { background-color: #1f1f1f; }
.stApp { background-color: #1f1f1f; color: white; }

/* CARDS */
[data-testid="stMetric"] {
    background-color: #2c2c2c;
    padding: 15px;
    border-radius: 10px;
    border-left: 5px solid #2ecc71;
}

/* ✅ LABEL VISÍVEL */
[data-testid="stMetricLabel"] {
    color: #E0E0E0 !important;
    font-size: 14px;
}

/* VALOR */
[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-size: 28px;
    font-weight: bold;
}

/* DELTA */
[data-testid="stMetricDelta"] {
    color: #2ecc71 !important;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

st.title("📊 Painel Operacional - Projeto Remineralizador")

# =========================
# FUNÇÕES
# =========================
def normalizar(texto):
    return ''.join(
        c for c in unicodedata.normalize('NFD', texto)
        if unicodedata.category(c) != 'Mn'
    ).lower()

def estilo_plot(fig):
    fig.update_layout(
        template="plotly_dark",
        plot_bgcolor="#1f1f1f",
        paper_bgcolor="#1f1f1f",
        font=dict(color="white"),
        xaxis=dict(tickangle=-45, showgrid=False),
        yaxis=dict(showgrid=True, gridcolor="#444444"),
        legend=dict(orientation="h", y=-0.25)
    )
    return fig

# =========================
# TELA 1
# =========================
df = pd.read_excel("dados/Controle_de_Aplicação_REMIN.xlsx")
df.columns = df.columns.str.strip()

df_agrupado = df.groupby(
    ["Nome da Propriedade", "Proprietário"]
).agg({
    "Qtd. Mat. Apl. (t)": "sum",
    "Qtd Material (t)": "sum"
}).reset_index()

df_agrupado["Fazenda_Prop"] = (
    df_agrupado["Nome da Propriedade"] + "<br>" + df_agrupado["Proprietário"]
)

total_aplicado = df_agrupado["Qtd. Mat. Apl. (t)"].sum()
total_meta = df_agrupado["Qtd Material (t)"].sum()
atingimento = (total_aplicado / total_meta) * 100

st.subheader("Aplicação")

colA, colB, colC = st.columns(3)

colA.metric("Total Aplicado", f"{total_aplicado:,.0f} t")
colB.metric("Total Meta", f"{total_meta:,.0f} t")
colC.metric("Atingimento", f"{atingimento:.1f}%")

fig = go.Figure()

fig.add_trace(go.Bar(
    x=df_agrupado["Fazenda_Prop"],
    y=df_agrupado["Qtd. Mat. Apl. (t)"],
    name="Real",
    marker_color="#2ecc71"
))

fig.add_trace(go.Scatter(
    x=df_agrupado["Fazenda_Prop"],
    y=df_agrupado["Qtd Material (t)"],
    name="Meta",
    mode="lines+markers",
    line=dict(color="#f1c40f", width=2)
))

st.plotly_chart(estilo_plot(fig), use_container_width=True, key="t1")

# =========================
# DADOS PRINCIPAIS
# =========================
df_painel = pd.read_excel("dados/Painel_Controle_REMIN.xlsx")
df_painel.columns = df_painel.columns.str.strip()
df_painel["Data"] = pd.to_datetime(df_painel["Data"])
df_painel = df_painel.sort_values("Data")

col_agua = None
for col in df_painel.columns:
    if "agua" in normalizar(col):
        col_agua = col

# =========================
# TELA 2
# =========================
st.markdown("---")
st.subheader("📈 Produção")

col1, col2, col3 = st.columns([3,3,1])

with col1:
    fig = px.line(df_painel, x="Data", y="Producao", title="Produção")
    fig.update_traces(line=dict(color="#f1c40f"))
    st.plotly_chart(estilo_plot(fig), use_container_width=True, key="p2")

with col2:
    fig = px.line(df_painel, x="Data", y="Eficiencia", title="Eficiência")
    fig.update_traces(line=dict(color="#f1c40f"))
    st.plotly_chart(estilo_plot(fig), use_container_width=True, key="e2")

with col3:
    st.metric("Produção", f"{df_painel['Producao'].iloc[-1]:,.0f}")
    st.metric("Eficiência", f"{df_painel['Eficiencia'].iloc[-1]:.2f}%")

col4, col5, col6 = st.columns([3,3,1])

with col4:
    fig = px.line(df_painel, x="Data", y="Consumo Diesel (L)", title="Diesel")
    fig.update_traces(line=dict(color="#f1c40f"))
    st.plotly_chart(estilo_plot(fig), use_container_width=True, key="d2")

with col5:
    fig = px.line(df_painel, x="Data", y="Qtd Amostras", title="Amostras")
    fig.update_traces(line=dict(color="#f1c40f"))
    st.plotly_chart(estilo_plot(fig), use_container_width=True, key="a2")

with col6:
    st.metric("Diesel", f"{df_painel['Consumo Diesel (L)'].iloc[-1]:,.0f}")
    st.metric("Amostras", f"{df_painel['Qtd Amostras'].iloc[-1]}")

# =========================
# TELA 3
# =========================
st.markdown("---")
st.subheader("⚙️ Controle")

col1, col2, col3 = st.columns([3,3,1])

with col1:
    fig = px.line(df_painel, x="Data", y="Custo", title="Custo")
    fig.update_traces(line=dict(color="#f1c40f"))
    st.plotly_chart(estilo_plot(fig), use_container_width=True, key="c3")

with col2:
    fig = px.line(df_painel, x="Data", y="Producao", title="Produção")
    fig.update_traces(line=dict(color="#f1c40f"))
    st.plotly_chart(estilo_plot(fig), use_container_width=True, key="p3")

with col3:
    st.metric("Dias Monitorados", len(df_painel))
    st.metric("Custo Atual", f"{df_painel['Custo'].iloc[-1]:,.0f}")

col4, col5, col6 = st.columns([3,3,1])

with col4:
    fig = px.line(df_painel, x="Data", y="Qtd Amostras", title="Notas")
    fig.update_traces(line=dict(color="#f1c40f"))
    st.plotly_chart(estilo_plot(fig), use_container_width=True, key="n3")

with col5:
    if col_agua:
        fig = px.line(df_painel, x="Data", y=col_agua, title="Água")
        fig.update_traces(line=dict(color="#f1c40f"))
        st.plotly_chart(estilo_plot(fig), use_container_width=True, key="g3")
    else:
        st.warning("Coluna de água não encontrada")

with col6:
    st.metric("Produção Total", f"{df_painel['Producao'].sum():,.0f}")
    st.metric("Total Amostras", f"{df_painel['Qtd Amostras'].sum()}")

# =========================
# TELA 4
# =========================
st.markdown("---")
st.subheader("🧪 Qualidade")

df_teor = pd.read_excel("dados/teor_elementos (1).xlsx")
df_teor["Data"] = pd.to_datetime(df_teor["Data"])

data_sel = st.selectbox("Data", df_teor["Data"].unique())

df_plot = df_teor[df_teor["Data"] == data_sel].iloc[0]

df_plot = pd.DataFrame({
    "Elemento": df_teor.columns[1:],
    "Teor": df_plot[1:].values
})

col1, col2 = st.columns([4,1])

with col1:
    fig = px.bar(df_plot, x="Elemento", y="Teor")
    fig.update_traces(marker_color="#2ecc71")
    st.plotly_chart(estilo_plot(fig), use_container_width=True, key="q")

with col2:
    st.metric("Média", f"{df_plot['Teor'].mean():.2f}")
    st.metric("Máx", f"{df_plot['Teor'].max():.2f}")
    st.metric("Mín", f"{df_plot['Teor'].min():.2f}")
