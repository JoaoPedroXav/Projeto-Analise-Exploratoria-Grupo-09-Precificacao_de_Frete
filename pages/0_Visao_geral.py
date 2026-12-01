import streamlit as st

from dashboard_utils import (
    brl,
    cabecalho,
    configurar_pagina,
    inteiro,
    kpis,
    obter_dados,
    secao,
)


configurar_pagina("Painel de Fretes", "Visão geral")
dados = obter_dados()
pedidos = dados.loc[dados["linha_unica_pedido"] == 1].copy()

cabecalho(
    "Entenda seus custos de entrega",
    "Uma visão clara de quanto custa entregar, onde o frete pesa mais e como os produtos influenciam esse custo.",
    "Painel de gestão de frete",
)

st.markdown(
    """
    <section class="welcome-panel">
        <div class="welcome-eyebrow">PAINEL EXECUTIVO</div>
        <h2>Decisões melhores começam com uma visão clara.</h2>
        <p>Explore os números da operação e encontre os pontos que merecem atenção.
        Escolha uma análise abaixo para começar.</p>
    </section>
    """,
    unsafe_allow_html=True,
)

secao("Resumo da operação")
periodo_inicio = pedidos["order_purchase_timestamp"].min()
periodo_fim = pedidos["order_purchase_timestamp"].max()
periodo = (
    f"{periodo_inicio:%m/%Y} – {periodo_fim:%m/%Y}"
    if pedidos["order_purchase_timestamp"].notna().any()
    else "Período não disponível"
)

kpis(
    [
        {
            "label": "Pedidos entregues",
            "value": inteiro(pedidos["order_id"].nunique()),
            "help": f"Pedidos únicos · {periodo}",
        },
        {
            "label": "Total gasto com frete",
            "value": brl(pedidos["frete_pedido"].sum()),
            "help": "Soma do frete dos pedidos",
        },
        {
            "label": "Frete médio por pedido",
            "value": brl(pedidos["frete_pedido"].mean()),
            "help": "Média por pedido entregue",
        },
        {
            "label": "Estados atendidos",
            "value": inteiro(pedidos["customer_state"].nunique()),
            "help": "Destinos presentes na base",
        },
    ]
)

secao("Escolha por onde começar")
cards = [
    {
        "number": "01",
        "icon": "📍",
        "title": "Onde o frete pesa mais?",
        "description": "Compare estados pelo custo de entrega e pela parcela do pedido comprometida com frete.",
        "path": "pages/1_Frete_por_estado.py",
        "link": "Comparar estados",
    },
    {
        "number": "02",
        "icon": "📦",
        "title": "O que influencia o custo?",
        "description": "Veja como peso e dimensões dos produtos se relacionam com o valor cobrado.",
        "path": "pages/2_Peso_dimensoes_e_frete.py",
        "link": "Explorar produtos",
    },
    {
        "number": "03",
        "icon": "📊",
        "title": "Onde está o maior impacto?",
        "description": "Relacione quantidade de pedidos, custo total e impacto do frete por região e rota.",
        "path": "pages/3_Volume_e_impacto_regional.py",
        "link": "Ver impacto regional",
    },
]

cols = st.columns(3, gap="medium")
for col, card in zip(cols, cards):
    with col:
        st.markdown(
            f"""
            <div class="analysis-card">
                <div class="analysis-card-top">
                    <span class="analysis-card-icon">{card["icon"]}</span>
                    <span class="analysis-card-number">{card["number"]}</span>
                </div>
                <h3>{card["title"]}</h3>
                <p>{card["description"]}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.page_link(
            card["path"],
            label=card["link"],
            icon=":material/arrow_forward:",
            use_container_width=True,
        )

st.caption(
    "Os resultados descrevem os pedidos entregues disponíveis na base analítica. "
    "As relações observadas não representam, por si só, causa e efeito."
)
