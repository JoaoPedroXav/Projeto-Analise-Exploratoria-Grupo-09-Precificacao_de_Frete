import pandas as pd
import plotly.express as px
import streamlit as st

from dashboard_utils import (
    BLUE,
    NAVY,
    brl,
    cabecalho,
    configurar_pagina,
    filtrar_periodo,
    inteiro,
    insight,
    kpis,
    mostrar,
    obter_dados,
    opcao_todos,
    pct,
    secao,
    slider_minimo,
    tabela,
)


configurar_pagina("Frete por estado", "Comparação regional")
cabecalho(
    "Frete por estado",
    "Compare o custo de entrega e quanto ele representa no valor dos pedidos em cada estado.",
    "Comparação regional",
)

df = obter_dados()
d = df[
    (df["linha_unica_pedido"] == 1)
    & df["customer_state"].notna()
    & df["frete_pedido"].notna()
    & df["frete_pct_pedido"].notna()
    & df["order_purchase_timestamp"].notna()
].copy()

if d.empty:
    st.warning("Não existem dados suficientes para esta análise.")
    st.stop()

with st.sidebar:
    st.markdown("#### Ajuste a análise")
    d = filtrar_periodo(d, "order_purchase_timestamp")
    estados = ["Todos"] + opcao_todos(d["customer_state"])
    estado = st.selectbox("Estado de entrega", estados)
    if estado != "Todos":
        d = d[d["customer_state"].astype(str) == estado]

if d.empty:
    st.warning("Nenhum pedido encontrado com os filtros selecionados.")
    st.stop()

pedidos_por_estado = d.groupby("customer_state")["order_id"].nunique()
with st.sidebar:
    minimo = slider_minimo(
        "Mínimo de pedidos por estado",
        pedidos_por_estado.values,
        "minimo_pedidos_estado",
    )

por_estado = (
    d.groupby("customer_state", observed=True)
    .agg(
        pedidos=("order_id", "nunique"),
        frete_total=("frete_pedido", "sum"),
        frete_medio=("frete_pedido", "mean"),
        participacao_frete=("frete_pct_pedido", "median"),
    )
    .reset_index()
)
por_estado = por_estado[por_estado["pedidos"] >= minimo].sort_values(
    "participacao_frete", ascending=False
)

if por_estado.empty:
    st.warning("Nenhum estado atende à quantidade mínima selecionada.")
    st.stop()

pedidos = por_estado["pedidos"].sum()
frete_total = por_estado["frete_total"].sum()
participacao = por_estado["participacao_frete"].median()
frete_medio = por_estado["frete_medio"].mean()

secao("Indicadores principais")
kpis([
    {"label": "Pedidos analisados", "value": inteiro(pedidos), "help": "Pedidos únicos"},
    {"label": "Total gasto com frete", "value": brl(frete_total), "help": "Soma dos pedidos selecionados"},
    {"label": "Parcela do pedido no frete", "value": pct(participacao), "help": "Mediana dos resultados por estado"},
    {"label": "Frete médio por pedido", "value": brl(frete_medio), "help": "Média dos resultados por estado"},
])

secao("Comparação entre estados")
col1, col2 = st.columns(2)
with col1:
    fig = px.bar(
        por_estado.sort_values("participacao_frete"),
        x="participacao_frete", y="customer_state", orientation="h",
        labels={"participacao_frete": "Participação do frete", "customer_state": "Estado"},
        color_discrete_sequence=[BLUE],
        title="Parcela do pedido usada no frete",
    )
    fig.update_traces(texttemplate="%{x:.0%}", textposition="outside", cliponaxis=False)
    fig.update_xaxes(tickformat=".0%")
    mostrar(fig, 430)
with col2:
    fig = px.bar(
        por_estado.sort_values("frete_total"),
        x="frete_total", y="customer_state", orientation="h",
        labels={"frete_total": "Frete total", "customer_state": "Estado"},
        color_discrete_sequence=[NAVY],
        title="Total gasto com frete por estado",
    )
    fig.update_xaxes(tickprefix="R$ ", tickformat=",.0f")
    mostrar(fig, 430)

secao("Ranking dos estados")
ranking = por_estado.copy()
ranking["Pedidos"] = ranking["pedidos"].map(inteiro)
ranking["Frete total"] = ranking["frete_total"].map(brl)
ranking["Frete médio"] = ranking["frete_medio"].map(brl)
ranking["Participação do frete"] = ranking["participacao_frete"].map(pct)
tabela(ranking[["customer_state", "Pedidos", "Frete total", "Frete médio", "Participação do frete"]].rename(columns={"customer_state": "Estado"}))

maior = por_estado.iloc[0]
insight(
    f"A maior mediana de participação do frete é do estado "
    f"<b>{maior['customer_state']}</b>, com <b>{pct(maior['participacao_frete'])}</b>."
)
