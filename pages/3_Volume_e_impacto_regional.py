import pandas as pd
import plotly.express as px
import streamlit as st

from dashboard_utils import (
    BLUE,
    NAVY,
    brl,
    cabecalho,
    configurar_pagina,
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


configurar_pagina("Volume e impacto regional", "Análise complementar")
cabecalho(
    "Volume e impacto dos custos de frete",
    "Descubra onde há mais entregas, maior gasto total e maior peso do frete no pedido.",
    "Análise complementar",
)

df = obter_dados()
d = df[
    df["linha_unica_pedido"].eq(1)
    & df["regiao_cliente"].notna()
    & df["regiao_vendedor"].notna()
    & df["tipo_rota"].notna()
    & df["frete_pedido"].notna()
    & df["valor_produtos_pedido"].notna()
    & df["frete_pct_pedido"].notna()
].copy()

if d.empty:
    st.warning("Não existem dados suficientes para esta análise.")
    st.stop()

with st.sidebar:
    st.markdown("#### Ajuste a análise")
    grupos_regiao = ["Todas"] + opcao_todos(d["regiao_cliente"])
    regiao = st.selectbox("Região de entrega", grupos_regiao, key="impacto_regiao")
    grupos_rota = ["Todas"] + opcao_todos(d["tipo_rota"])
    rota = st.selectbox("Tipo de rota", grupos_rota, key="impacto_rota")
    grupos_origem = ["Todas"] + opcao_todos(d["regiao_vendedor"])
    origem = st.selectbox("Região de origem", grupos_origem, key="impacto_origem")

if regiao != "Todas":
    d = d[d["regiao_cliente"] == regiao]
if rota != "Todas":
    d = d[d["tipo_rota"] == rota]
if origem != "Todas":
    d = d[d["regiao_vendedor"] == origem]

if d.empty:
    st.warning("Nenhum pedido encontrado com os filtros selecionados.")
    st.stop()

por_grupo = (
    d.groupby(["regiao_cliente", "tipo_rota"], observed=True)
    .agg(
        pedidos=("order_id", "nunique"),
        frete_total=("frete_pedido", "sum"),
        frete_medio=("frete_pedido", "mean"),
        valor_medio_pedido=("valor_produtos_pedido", "mean"),
        impacto_mediano=("frete_pct_pedido", "median"),
    )
    .reset_index()
)
if por_grupo.empty:
    st.warning("Nenhum grupo está disponível para análise.")
    st.stop()

with st.sidebar:
    minimo = slider_minimo(
        "Mínimo de pedidos por grupo",
        por_grupo["pedidos"].tolist(),
        "impacto_minimo_pedidos",
    )
por_grupo = por_grupo[por_grupo["pedidos"] >= minimo].copy()
if por_grupo.empty:
    st.warning("Nenhum grupo atende à quantidade mínima selecionada.")
    st.stop()

por_grupo["participacao_volume"] = por_grupo["pedidos"] / por_grupo["pedidos"].sum()
custo_total = por_grupo["frete_total"].sum()
por_grupo["participacao_custo"] = por_grupo["frete_total"] / custo_total

secao("Indicadores principais")
kpis([
    {"label": "Pedidos analisados", "value": f"{por_grupo['pedidos'].sum():,}".replace(",", "."), "help": "Pedidos únicos"},
    {"label": "Total gasto com frete", "value": brl(custo_total), "help": "Soma dos pedidos selecionados"},
    {"label": "Frete no valor do pedido", "value": pct(por_grupo["impacto_mediano"].median()), "help": "Parcela típica do valor dos produtos"},
    {"label": "Frete médio por pedido", "value": brl(por_grupo["frete_medio"].mean()), "help": "Média dos grupos selecionados"},
])

secao("Volume e custo por região e rota")
col1, col2 = st.columns(2)
with col1:
    fig = px.bar(
        por_grupo.sort_values("pedidos"),
        x="pedidos", y="regiao_cliente", color="tipo_rota", barmode="group", orientation="h",
        labels={"pedidos": "Quantidade de pedidos", "regiao_cliente": "Região", "tipo_rota": "Tipo de rota"},
        title="Concentração do volume de pedidos",
        color_discrete_sequence=[NAVY, BLUE, "#4C8BF5"],
    )
    mostrar(fig, 420)
with col2:
    fig = px.bar(
        por_grupo.sort_values("frete_total"),
        x="frete_total", y="regiao_cliente", color="tipo_rota", barmode="group", orientation="h",
        labels={"frete_total": "Custo total", "regiao_cliente": "Região", "tipo_rota": "Tipo de rota"},
        title="Concentração do custo total",
        color_discrete_sequence=[NAVY, BLUE, "#4C8BF5"],
    )
    fig.update_xaxes(tickprefix="R$ ", tickformat=",.0f")
    mostrar(fig, 420)

secao("Comprometimento financeiro")
col1, col2 = st.columns([1.45, 1])
with col1:
    fig = px.scatter(
        por_grupo,
        x="participacao_volume",
        y="impacto_mediano",
        size="frete_total",
        color="tipo_rota",
        hover_data={
            "regiao_cliente": True,
            "pedidos": True,
            "frete_total": ":.2f",
            "participacao_volume": ":.1%",
            "impacto_mediano": ":.1%",
        },
        labels={
            "participacao_volume": "Participação no volume",
            "impacto_mediano": "Frete / valor dos produtos",
            "tipo_rota": "Tipo de rota",
        },
        title="Participação nos pedidos x frete no valor da compra",
        color_discrete_sequence=[NAVY, BLUE, "#4C8BF5"],
    )
    fig.update_xaxes(tickformat=".0%")
    fig.update_yaxes(tickformat=".0%")
    mostrar(fig, 430)
with col2:
    ranking_impacto = por_grupo.sort_values("impacto_mediano", ascending=False).head(8).copy()
    ranking_impacto["Impacto"] = ranking_impacto["impacto_mediano"].map(pct)
    ranking_impacto["Pedidos"] = ranking_impacto["pedidos"].map(lambda x: f"{int(x):,}".replace(",", "."))
    ranking_impacto["Frete total"] = ranking_impacto["frete_total"].map(brl)
    tabela(
        ranking_impacto[["regiao_cliente", "tipo_rota", "Pedidos", "Frete total", "Impacto"]].rename(
            columns={"regiao_cliente": "Região", "tipo_rota": "Rota"}
        ),
        430,
    )

secao("Detalhamento dos grupos")
detalhe = por_grupo.copy()
detalhe["Participação no volume"] = detalhe["participacao_volume"].map(pct)
detalhe["Participação no custo"] = detalhe["participacao_custo"].map(pct)
detalhe["Frete médio"] = detalhe["frete_medio"].map(brl)
detalhe["Impacto mediano"] = detalhe["impacto_mediano"].map(pct)
detalhe["Frete total"] = detalhe["frete_total"].map(brl)
detalhe["Pedidos"] = detalhe["pedidos"].map(lambda x: f"{int(x):,}".replace(",", "."))
tabela(
    detalhe[
        ["regiao_cliente", "tipo_rota", "Pedidos", "Frete total", "Frete médio",
         "Participação no volume", "Participação no custo", "Impacto mediano"]
    ].rename(columns={"regiao_cliente": "Região", "tipo_rota": "Tipo de rota"}),
)

maior_volume = por_grupo.loc[por_grupo["pedidos"].idxmax()]
maior_impacto = por_grupo.loc[por_grupo["impacto_mediano"].idxmax()]
maior_custo = por_grupo.loc[por_grupo["frete_total"].idxmax()]
insight(
    f"<b>Maior volume:</b> {maior_volume['regiao_cliente']} — rota "
    f"{maior_volume['tipo_rota']} ({int(maior_volume['pedidos'])} pedidos). "
    f"<b>Maior custo total:</b> {maior_custo['regiao_cliente']} — rota "
    f"{maior_custo['tipo_rota']} ({brl(maior_custo['frete_total'])}). "
    f"<b>Maior impacto proporcional:</b> {maior_impacto['regiao_cliente']} — rota "
    f"{maior_impacto['tipo_rota']} ({pct(maior_impacto['impacto_mediano'])})."
)
