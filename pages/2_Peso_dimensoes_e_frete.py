import pandas as pd
import plotly.express as px
import streamlit as st

from dashboard_utils import (
    FAIXAS,
    BLUE,
    NAVY,
    br,
    brl,
    cabecalho,
    configurar_pagina,
    insight,
    kpis,
    mostrar,
    obter_dados,
    opcao_todos,
    secao,
    tabela,
)


configurar_pagina("Peso e dimensões", "Características físicas")
cabecalho(
    "Peso, dimensões e frete",
    "Veja como o peso e o tamanho das embalagens se relacionam com o custo de entrega.",
    "Características físicas",
)

df = obter_dados()
d = df[
    df["peso_tarifavel_kg"].notna()
    & df["freight_value"].notna()
    & (df["peso_tarifavel_kg"] > 0)
    & (df["freight_value"] >= 0)
].copy()

if d.empty:
    st.warning("Não existem dados suficientes para esta análise.")
    st.stop()

with st.sidebar:
    st.markdown("#### Ajuste a análise")
    categorias = ["Todas"] + opcao_todos(d["product_category_name"])
    categoria = st.selectbox(
        "Categoria do produto",
        categorias,
        format_func=lambda valor: valor.replace("_", " ").capitalize()
        if valor != "Todas"
        else valor,
    )
    if categoria != "Todas":
        d = d[d["product_category_name"].astype(str) == categoria]
    faixas = ["Todas"] + [faixa for faixa in FAIXAS if faixa in d["faixa_peso"].dropna().unique()]
    faixa = st.selectbox("Faixa de peso", faixas)
    if faixa != "Todas":
        d = d[d["faixa_peso"] == faixa]

if d.empty:
    st.warning("Nenhum item encontrado com os filtros selecionados.")
    st.stop()

itens = d[["order_id", "order_item_id"]].drop_duplicates().shape[0]
kpis([
    {"label": "Itens analisados", "value": f"{itens:,}".replace(",", "."), "help": "Itens únicos"},
    {"label": "Frete médio por item", "value": brl(d["freight_value"].mean()), "help": "Valor médio cobrado"},
    {"label": "Peso médio do produto", "value": f"{br(d['peso_tarifavel_kg'].mean(), 2)} kg", "help": "Peso usado no transporte"},
    {"label": "Frete típico por kg", "value": brl(d["frete_por_kg_tarifavel"].median()), "help": "Valor mediano por item"},
])

amostra = d.sample(n=min(len(d), 6000), random_state=42)
secao("Relação entre características e frete")
col1, col2 = st.columns(2)
with col1:
    fig = px.scatter(
        amostra, x="peso_tarifavel_kg", y="freight_value", opacity=0.45,
        labels={"peso_tarifavel_kg": "Peso do produto (kg)", "freight_value": "Custo de entrega (R$)"},
        title="Peso do produto x custo de entrega",
        color_discrete_sequence=[BLUE],
    )
    fig.update_traces(marker=dict(size=7))
    fig.update_yaxes(tickprefix="R$ ", tickformat=",.0f")
    mostrar(fig, 380)
with col2:
    volume = amostra.dropna(subset=["volume_cm3"])
    if not volume.empty:
        fig = px.scatter(
            volume, x="volume_cm3", y="freight_value", opacity=0.45,
            labels={"volume_cm3": "Tamanho da embalagem (cm³)", "freight_value": "Custo de entrega (R$)"},
            title="Tamanho da embalagem x custo de entrega",
            color_discrete_sequence=[NAVY],
        )
        fig.update_yaxes(tickprefix="R$ ", tickformat=",.0f")
        mostrar(fig, 380)
    else:
        st.info("Não há dados de volume suficientes.")

secao("Frete por faixa de peso")
d_faixa = d.dropna(subset=["faixa_peso"]).copy()
d_faixa["faixa_peso"] = pd.Categorical(d_faixa["faixa_peso"], categories=FAIXAS, ordered=True)
por_faixa = d_faixa.groupby("faixa_peso", observed=True).agg(
    itens=("freight_value", "size"),
    frete_medio=("freight_value", "mean"),
    frete_kg=("frete_por_kg_tarifavel", "median"),
).reset_index()

col1, col2 = st.columns(2)
with col1:
    fig = px.bar(por_faixa, x="faixa_peso", y="frete_medio", text_auto=".2f",
                 title="Custo médio de entrega por peso", color_discrete_sequence=[BLUE],
                 labels={"faixa_peso": "Peso do produto", "frete_medio": "Custo médio (R$)"})
    fig.update_yaxes(tickprefix="R$ ", tickformat=",.0f")
    mostrar(fig, 380)
with col2:
    fig = px.bar(por_faixa, x="faixa_peso", y="frete_kg", text_auto=".2f",
                 title="Custo por kg em cada faixa", color_discrete_sequence=[NAVY],
                 labels={"faixa_peso": "Peso do produto", "frete_kg": "Custo por kg (R$)"})
    fig.update_yaxes(tickprefix="R$ ", tickformat=",.0f")
    mostrar(fig, 380)

secao("Ranking por faixa")
ranking = por_faixa.copy()
ranking["Itens"] = ranking["itens"].map(lambda x: f"{int(x):,}".replace(",", "."))
ranking["Frete médio"] = ranking["frete_medio"].map(brl)
ranking["Frete por kg"] = ranking["frete_kg"].map(brl)
tabela(ranking[["faixa_peso", "Itens", "Frete médio", "Frete por kg"]].rename(columns={"faixa_peso": "Faixa de peso"}))

if not por_faixa.empty:
    maior = por_faixa.loc[por_faixa["frete_medio"].idxmax()]
    insight(f"A faixa com maior frete médio é <b>{maior['faixa_peso']}</b>, com <b>{brl(maior['frete_medio'])}</b> por item.")
