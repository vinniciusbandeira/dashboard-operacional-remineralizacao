import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.dates as mdates
from datetime import datetime
import os
import textwrap

plt.style.use("dark_background")

# =========================
# DADOS
# =========================
df = pd.read_excel("dados/Painel_Controle_REMIN.xlsx")
df.columns = df.columns.str.strip()
df["Data"] = pd.to_datetime(df["Data"])
df = df.sort_values("Data")

df_app = pd.read_excel("dados/Controle_de_Aplicação_REMIN.xlsx")
df_app.columns = df_app.columns.str.strip()

df_teor = pd.read_excel("dados/teor_elementos (1).xlsx")

# =========================
# FUNÇÃO VARIAÇÃO
# =========================
def variacao(col):
    if len(col) < 2 or col.iloc[-2] == 0:
        return 0
    return ((col.iloc[-1] - col.iloc[-2]) / col.iloc[-2]) * 100

# =========================
# MÉTRICAS
# =========================
prod_total = df["Producao"].sum()
var_prod = variacao(df["Producao"])

ef_media = df["Eficiencia"].mean()
var_ef = variacao(df["Eficiencia"])

diesel_total = df["Consumo Diesel (L)"].sum()
var_diesel = variacao(df["Consumo Diesel (L)"])

amostras_total = df["Qtd Amostras"].sum()
var_amostras = variacao(df["Qtd Amostras"])

custo_medio = df["Custo"].mean()
var_custo = variacao(df["Custo"])

agua_total = df["Consumo Água (L)"].sum()

po_rocha_total = df["Producao"].sum()
var_po_rocha = variacao(df["Producao"])

notas_total = df["Qtd Amostras"].sum()
var_notas = variacao(df["Qtd Amostras"])

dias = len(df)

# =========================
# AGRUPAMENTO APLICAÇÃO
# =========================
df_agr = df_app.groupby(
    ["Nome da Propriedade", "Proprietário"]
).sum().reset_index()

# 🔥 FUNÇÃO PARA QUEBRAR TEXTO
def quebrar_texto(texto, largura=18):
    return "\n".join(textwrap.wrap(texto, largura))

df_agr["Label"] = (
    df_agr["Nome da Propriedade"] + " - " + df_agr["Proprietário"]
)

df_agr["Label_wrapped"] = df_agr["Label"].apply(lambda x: quebrar_texto(x, 18))

# =========================
# FIGURA
# =========================
fig = plt.figure(figsize=(20, 14))

gs = gridspec.GridSpec(
    6, 12,
    height_ratios=[0.7, 0.7, 3.5, 2.4, 2.4, 3]
)

fig.subplots_adjust(left=0.03, right=0.98, top=0.93, bottom=0.05)
gs.update(hspace=0.6, wspace=0.3)

fig.suptitle("DASHBOARD OPERACIONAL", fontsize=18, fontweight="bold")

# =========================
# KPI
# =========================
def kpi(ax, title, value):
    ax.set_facecolor("#1e1e1e")
    ax.text(0.5, 0.6, value, ha="center", fontsize=12, weight="bold")
    ax.text(0.5, 0.25, title, ha="center", fontsize=8.5)
    ax.set_xticks([])
    ax.set_yticks([])

# =========================
# CARDS (2 LINHAS)
# =========================
cards_titles = [
    "Total Produção","Var Produção","Ef Média","Var Eficiência","Total Diesel","Var Diesel",
    "Total Amostras","Var Amostras","Dias Monitorados","Var Custo","Total Água","Total Pó Rocha"
]

cards_values = [
    f"{prod_total:,.0f}", f"{var_prod:.1f}%", f"{ef_media:.1f}%", f"{var_ef:.1f}%",
    f"{diesel_total:,.0f}", f"{var_diesel:.1f}%", f"{amostras_total}",
    f"{var_amostras:.1f}%", f"{dias}", f"{var_custo:.1f}%",
    f"{agua_total:,.0f}", f"{po_rocha_total:,.0f}"
]

for i in range(6):
    kpi(fig.add_subplot(gs[0, i*2:(i+1)*2]), cards_titles[i], cards_values[i])

for i in range(6):
    kpi(fig.add_subplot(gs[1, i*2:(i+1)*2]), cards_titles[i+6], cards_values[i+6])

# =========================
# APLICAÇÃO (FINAL)
# =========================
ax1 = fig.add_subplot(gs[2, :])

ax1.bar(df_agr["Label_wrapped"],
        df_agr["Qtd. Mat. Apl. (t)"],
        color="#2ecc71")

ax1.plot(df_agr["Label_wrapped"],
         df_agr["Qtd Material (t)"],
         color="#f1c40f",
         marker='o',
         linewidth=2.5)

ax1.set_title("Aplicação - Real x Meta")

# 🔥 AJUSTE FINAL DE EIXO
ax1.tick_params(axis='x', labelsize=8)
plt.setp(ax1.get_xticklabels(), rotation=0)

# =========================
# FUNÇÃO LINHA
# =========================
def linha(ax, data, y, titulo):
    ax.plot(data, y, color="#f1c40f", marker="o", linewidth=2.5)
    ax.scatter(data.iloc[-1], y.iloc[-1], color="yellow", s=70)
    ax.set_title(titulo)
    ax.grid(axis="y", alpha=0.2)

time_axes = []

ax_p = fig.add_subplot(gs[3, 0:3]); linha(ax_p, df["Data"], df["Producao"], "Produção"); time_axes.append(ax_p)
ax_e = fig.add_subplot(gs[3, 3:6]); linha(ax_e, df["Data"], df["Eficiencia"], "Eficiência"); time_axes.append(ax_e)
ax_d = fig.add_subplot(gs[3, 6:9]); linha(ax_d, df["Data"], df["Consumo Diesel (L)"], "Diesel"); time_axes.append(ax_d)
ax_a = fig.add_subplot(gs[3, 9:12]); linha(ax_a, df["Data"], df["Qtd Amostras"], "Amostras"); time_axes.append(ax_a)

ax_c = fig.add_subplot(gs[4, 0:3]); linha(ax_c, df["Data"], df["Custo"], "Custo"); time_axes.append(ax_c)
ax_n = fig.add_subplot(gs[4, 3:6]); linha(ax_n, df["Data"], df["Qtd Amostras"], "Notas"); time_axes.append(ax_n)
ax_ag = fig.add_subplot(gs[4, 6:9]); linha(ax_ag, df["Data"], df["Consumo Água (L)"], "Água"); time_axes.append(ax_ag)
ax_pr = fig.add_subplot(gs[4, 9:12]); linha(ax_pr, df["Data"], df["Producao"], "Pó de Rocha"); time_axes.append(ax_pr)

# =========================
# QUALIDADE
# =========================
df_plot = pd.DataFrame({
    "Elemento": df_teor.columns[1:],
    "Teor": df_teor.iloc[-1][1:].values
})

ax9 = fig.add_subplot(gs[5, :])

ax9.bar(df_plot["Elemento"], df_plot["Teor"], color="#2ecc71")
ax9.set_title("Teor por Elemento")

# =========================
# DATAS (APENAS TIME SERIES)
# =========================
for ax in time_axes:
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%d/%m'))
    plt.setp(ax.get_xticklabels(), rotation=30)

# =========================
# SALVAR
# =========================
os.makedirs("historico", exist_ok=True)

path = f"historico/dashboard_{datetime.now().strftime('%Y-%m-%d')}.png"

plt.savefig(path, dpi=300)
plt.close()

print("✅ DASHBOARD FINAL AJUSTADO (SEM SOBREPOSIÇÃO)")
