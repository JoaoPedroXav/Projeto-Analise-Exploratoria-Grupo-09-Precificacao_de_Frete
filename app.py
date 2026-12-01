
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st


# ============================================================
# 1. CONFIGURAÇÕES GERAIS
# ============================================================

# [IA] registro 17
st.set_page_config(
    page_title="Análise de Frete",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded",
)

PASTA_PROJETO = Path(__file__).parent
DATA_PATH = PASTA_PROJETO / "dados" / "base_analitica.csv"

# [IA] registro 17
NAVY = "#0B1F3A"
BLUE = "#1E63D6"
TEXT_MUTED = "#5B6B82"
GRID = "#E3EAF3"

SERIES = [
    NAVY,
    BLUE,
    "#4C8BF5",
    "#9CC0F7",
    "#2C4A72",
    "#B8CFEE",
]

FAIXAS = [
    "até 300 g",
    "300 g a 1 kg",
    "1 a 2 kg",
    "2 a 5 kg",
    "5 a 10 kg",
    "acima de 10 kg",
]

REGIOES = [
    "Norte",
    "Nordeste",
    "Centro-Oeste",
    "Sudeste",
    "Sul",
]

ROTULOS = {
    "product_weight_g": "Peso real (g)",
    "peso_tarifavel_kg": "Peso tarifável (kg)",
    "volume_cm3": "Volume (cm³)",
    "product_length_cm": "Comprimento (cm)",
    "product_height_cm": "Altura (cm)",
    "product_width_cm": "Largura (cm)",
}

COLUNAS = [
    "order_id",
    "order_item_id",
    "order_purchase_timestamp",
    "price",
    "freight_value",
    "product_category_name",
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm",
    "volume_cm3",
    "peso_tarifavel_kg",
    "customer_state",
    "seller_state",
    "regiao_cliente",
    "tipo_rota",
    "faixa_peso",
    "frete_pedido",
    "valor_total_pedido",
    "linha_unica_pedido",
    "qtd_itens_pedido",
    "frete_pct_pedido",
    "frete_por_kg_tarifavel",
    "regiao_vendedor",
    "frete_mediano_grupo",
    "frete_relativo",
]


# ============================================================
# 2. ESTILO VISUAL
# ============================================================

# [IA] registro 17
st.markdown(
    """
    <style>
        @import url(
            'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
        );

        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }

        .stApp {
            background-color: #F5F7FB;
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(
                180deg,
                #0B1F3A 0%,
                #122F52 100%
            );
        }

        [data-testid="stSidebar"] * {
            color: #FFFFFF;
        }

        [data-testid="stSidebar"] .stRadio label {
            color: #FFFFFF;
        }

        [data-testid="stSidebar"] .stRadio > div {
            gap: 8px;
        }

        [data-testid="stSidebar"] .stRadio
        div[role="radiogroup"] label {
            padding: 10px 12px;
            border-radius: 9px;
            transition: background 0.2s;
        }

        [data-testid="stSidebar"] .stRadio
        div[role="radiogroup"] label:hover {
            background: rgba(255,255,255,0.12);
        }

        .page-header {
            margin-bottom: 24px;
        }

        .page-title {
            color: #0B1F3A;
            font-size: 29px;
            font-weight: 800;
            margin-bottom: 5px;
        }

        .page-subtitle {
            color: #5B6B82;
            font-size: 14px;
            margin-bottom: 20px;
        }

        .section-title {
            color: #0B1F3A;
            font-size: 17px;
            font-weight: 700;
            margin-top: 22px;
            margin-bottom: 12px;
        }

        .kpi-card {
            background: white;
            border: 1px solid #E3EAF3;
            border-radius: 12px;
            padding: 18px;
            min-height: 112px;
            box-shadow: 0 2px 8px rgba(11,31,58,0.03);
        }

        .kpi-label {
            color: #5B6B82;
            font-size: 12px;
            font-weight: 600;
            margin-bottom: 10px;
        }

        .kpi-value {
            color: #0B1F3A;
            font-size: 24px;
            font-weight: 800;
        }

        .kpi-help {
            color: #8A98AA;
            font-size: 11px;
            margin-top: 5px;
        }

        .insight-box {
            background: #FFFFFF;
            border: 1px solid #DCE7F5;
            border-left: 4px solid #1E63D6;
            border-radius: 9px;
            padding: 15px 18px;
            color: #334155;
            font-size: 13px;
            line-height: 1.7;
            margin: 15px 0;
        }

        .info-box {
            background: #EEF4FC;
            border: 1px solid #DCE7F5;
            border-radius: 9px;
            padding: 13px 16px;
            color: #294566;
            font-size: 12px;
            line-height: 1.6;
            margin: 12px 0;
        }

        div[data-testid="stDataFrame"] {
            border: 1px solid #E3EAF3;
            border-radius: 10px;
        }

        div[data-testid="stPlotlyChart"] {
            background: white;
            border: 1px solid #E3EAF3;
            border-radius: 12px;
            padding: 8px;
        }

        div[data-testid="stMetric"] {
            background: white;
            padding: 15px;
            border: 1px solid #E3EAF3;
            border-radius: 10px;
        }

        hr {
            border-color: #E3EAF3;
        }

        #MainMenu {
            visibility: hidden;
        }

        footer {
            visibility: hidden;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 3. FUNÇÕES AUXILIARES
# ============================================================

# [IA] registro 17
def br(valor, casas=0):
    if pd.isna(valor):
        return "—"

    return (
        f"{valor:,.{casas}f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )


def brl(valor):
    if pd.isna(valor):
        return "—"

    return f"R$ {br(valor, 2)}"


def pct(valor):
    if pd.isna(valor):
        return "—"

    return f"{br(valor * 100, 2)}%"


def inteiro(valor):
    if pd.isna(valor):
        return "—"

    return br(valor, 0)


def mostrar(fig, altura=360):
    fig.update_layout(
        height=altura,
        template="plotly_white",
        font=dict(
            family="Inter",
            color=TEXT_MUTED,
            size=11,
        ),
        title_font=dict(
            color=NAVY,
            size=15,
        ),
        paper_bgcolor="white",
        plot_bgcolor="white",
        margin=dict(l=20, r=20, t=45, b=25),
        legend_title_text="",
    )

    fig.update_xaxes(
        showgrid=False,
        linecolor=GRID,
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor=GRID,
        zeroline=False,
    )

    st.plotly_chart(
        fig,
        width="stretch",
        config={
            "displayModeBar": False,
            "responsive": True,
        },
    )


def tabela(df, altura=350):
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        height=altura,
    )


def cabecalho(titulo, subtitulo):
    st.markdown(
        f"""
        <div class="page-header">
            <div class="page-title">{titulo}</div>
            <div class="page-subtitle">{subtitulo}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def secao(titulo):
    st.markdown(
        f'<div class="section-title">{titulo}</div>',
        unsafe_allow_html=True,
    )


def kpis(itens):
    colunas = st.columns(len(itens))

    for coluna, item in zip(colunas, itens):
        with coluna:
            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-label">{item["label"]}</div>
                    <div class="kpi-value">{item["value"]}</div>
                    <div class="kpi-help">{item.get("help", "")}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def filtrar_periodo(df, coluna):
    datas = df[coluna].dropna()

    if datas.empty:
        return df

    data_min = datas.min().date()
    data_max = datas.max().date()

    periodo = st.date_input(
        "Período de análise",
        value=(data_min, data_max),
        min_value=data_min,
        max_value=data_max,
        key=f"periodo_{coluna}",
    )

    if isinstance(periodo, (tuple, list)):
        if len(periodo) == 2:
            inicio, fim = periodo
        elif len(periodo) == 1:
            inicio = fim = periodo[0]
        else:
            inicio, fim = data_min, data_max
    else:
        inicio = fim = periodo

    return df[
        (df[coluna].dt.date >= inicio)
        & (df[coluna].dt.date <= fim)
    ]


def insight(texto):
    st.markdown(
        f'<div class="insight-box">{texto}</div>',
        unsafe_allow_html=True,
    )


def opcao_todos(serie):
    return sorted(
        serie.dropna().astype(str).unique().tolist()
    )


# ============================================================
# 4. CARREGAMENTO DOS DADOS
# ============================================================

@st.cache_data(show_spinner="Carregando base de dados...")
def carregar_dados(caminho, modificacao):

    df = pd.read_csv(caminho)

    faltantes = [
        coluna
        for coluna in COLUNAS
        if coluna not in df.columns
    ]

    if faltantes:
        raise ValueError(
            "As seguintes colunas não foram encontradas na base: "
            + ", ".join(faltantes)
        )

    df = df[COLUNAS].copy()

    df["order_purchase_timestamp"] = pd.to_datetime(
        df["order_purchase_timestamp"],
        errors="coerce",
    )

    numericas = [
        "price",
        "freight_value",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm",
        "volume_cm3",
        "peso_tarifavel_kg",
        "frete_pedido",
        "valor_total_pedido",
        "linha_unica_pedido",
        "qtd_itens_pedido",
        "frete_pct_pedido",
        "frete_por_kg_tarifavel",
        "frete_mediano_grupo",
        "frete_relativo",
    ]

    for coluna in numericas:
        df[coluna] = pd.to_numeric(
            df[coluna],
            errors="coerce",
        )

    df[numericas] = df[numericas].replace(
        [np.inf, -np.inf],
        np.nan,
    )

    return df


# ============================================================
# 5. PÁGINA 1 — FRETE POR ESTADO
# ============================================================

def pagina_estado(df):

    cabecalho(
        "Frete por estado",
        "Compare os custos de frete e sua participação no valor total dos pedidos.",
    )

    d = df[df["linha_unica_pedido"] == 1].copy()

    d = d.dropna(
        subset=[
            "order_id",
            "customer_state",
            "frete_pedido",
            "frete_pct_pedido",
            "order_purchase_timestamp",
        ]
    )

    if d.empty:
        st.warning("Não existem dados suficientes para esta análise.")
        return

    secao("Filtros da análise")

    col1, col2 = st.columns(2)

    with col1:
        d = filtrar_periodo(
            d,
            "order_purchase_timestamp",
        )

    with col2:
        estados = ["Todos"] + opcao_todos(
            d["customer_state"]
        )

        estado = st.selectbox(
            "Estado do cliente",
            estados,
            key="estado_cliente",
        )

        if estado != "Todos":
            d = d[
                d["customer_state"].astype(str) == estado
            ]

    minimo = st.slider(
        "Quantidade mínima de pedidos por estado",
        min_value=1,
        max_value=max(1, int(d["order_id"].nunique())),
        value=1,
    )

    if d.empty:
        st.warning("Nenhum pedido encontrado com os filtros selecionados.")
        return

    por_estado = (
        d.groupby("customer_state")
        .agg(
            pedidos=("order_id", "nunique"),
            frete_total=("frete_pedido", "sum"),
            frete_medio=("frete_pedido", "mean"),
            participacao_frete=("frete_pct_pedido", "median"),
        )
        .reset_index()
    )

    por_estado = por_estado[
        por_estado["pedidos"] >= minimo
    ].sort_values(
        "participacao_frete",
        ascending=False,
    )

    if por_estado.empty:
        st.warning("Nenhum estado atende à quantidade mínima selecionada.")
        return

    d = d[d["customer_state"].isin(por_estado["customer_state"])]
    pedidos = d["order_id"].nunique()
    frete_total = d["frete_pedido"].sum()
    participacao = d["frete_pct_pedido"].median()
    frete_medio = d["frete_pedido"].mean()

    secao("Indicadores principais")

    kpis([
        {
            "label": "Pedidos analisados",
            "value": inteiro(pedidos),
            "help": "Pedidos únicos",
        },
        {
            "label": "Frete total",
            "value": brl(frete_total),
            "help": "Soma dos fretes dos pedidos",
        },
        {
            "label": "Participação do frete",
            "value": pct(participacao),
            "help": "Mediana de frete_pct_pedido por pedido",
        },
        {
            "label": "Frete médio por pedido",
            "value": brl(frete_medio),
            "help": "Média por pedido",
        },
    ])

    secao("Comparação entre estados")

    col1, col2 = st.columns(2)

    with col1:
        grafico = por_estado.sort_values(
            "participacao_frete"
        )

        fig = px.bar(
            grafico,
            x="participacao_frete",
            y="customer_state",
            orientation="h",
            text=grafico["participacao_frete"].map(pct),
            labels={
                "participacao_frete": "Participação do frete",
                "customer_state": "Estado",
            },
            color_discrete_sequence=[BLUE],
            title="Participação do frete por estado",
        )

        fig.update_traces(
            textposition="outside",
            cliponaxis=False,
        )

        fig.update_xaxes(tickformat=".0%")

        mostrar(fig, altura=430)

    with col2:
        grafico = por_estado.sort_values("frete_total")

        fig = px.bar(
            grafico,
            x="frete_total",
            y="customer_state",
            orientation="h",
            labels={
                "frete_total": "Frete total",
                "customer_state": "Estado",
            },
            color_discrete_sequence=[NAVY],
            title="Frete total por estado",
        )

        fig.update_xaxes(
            tickprefix="R$ ",
            tickformat=",.0f",
        )

        mostrar(fig, altura=430)

    secao("Ranking dos estados")

    ranking = por_estado.copy()

    ranking["Participação do frete"] = (
        ranking["participacao_frete"].map(pct)
    )

    ranking["Frete total"] = (
        ranking["frete_total"].map(brl)
    )

    ranking["Frete médio"] = (
        ranking["frete_medio"].map(brl)
    )

    ranking["Pedidos"] = (
        ranking["pedidos"].map(inteiro)
    )

    ranking = ranking[
        [
            "customer_state",
            "Pedidos",
            "Frete total",
            "Frete médio",
            "Participação do frete",
        ]
    ].rename(
        columns={"customer_state": "Estado"}
    )

    tabela(ranking)

    maior = por_estado.iloc[0]

    insight(
        f"A maior mediana de participação do frete por pedido nesta "
        f"seleção é do estado "
        f"<b>{maior['customer_state']}</b>, com "
        f"<b>{pct(maior['participacao_frete'])}</b>. O valor representa "
        f"a participação típica do frete nos pedidos daquele estado."
    )

# ============================================================
# 6. PÁGINA 2 — PESO, DIMENSÕES E FRETE
# ============================================================

def pagina_peso(df):

    cabecalho(
        "Peso, dimensões e frete",
        "Investigue a relação entre características físicas dos produtos e os custos de entrega.",
    )

    d = df.dropna(
        subset=["peso_tarifavel_kg", "freight_value"]
    ).copy()
    d = d[
        (d["peso_tarifavel_kg"] > 0)
        & (d["freight_value"] >= 0)
    ]

    if d.empty:
        st.warning("Não existem dados suficientes para esta análise.")
        return

    secao("Filtros da análise")

    col1, col2 = st.columns(2)

    with col1:
        categorias = ["Todas"] + opcao_todos(
            d["product_category_name"]
        )

        categoria = st.selectbox(
            "Categoria do produto",
            categorias,
        )

        if categoria != "Todas":
            d = d[
                d["product_category_name"].astype(str)
                == categoria
            ]

    with col2:
        faixas = ["Todas"] + FAIXAS

        faixa = st.selectbox(
            "Faixa de peso",
            faixas,
        )

        if faixa != "Todas":
            d = d[d["faixa_peso"] == faixa]

    if d.empty:
        st.warning("Nenhum item encontrado com os filtros selecionados.")
        return

    total_itens = d[["order_id", "order_item_id"]].drop_duplicates().shape[0]
    frete_medio = d["freight_value"].mean()
    peso_medio = d["peso_tarifavel_kg"].mean()
    frete_kg = d["frete_por_kg_tarifavel"].median()

    secao("Indicadores principais")

    kpis([
        {
            "label": "Itens analisados",
            "value": inteiro(total_itens),
            "help": "Quantidade de itens",
        },
        {
            "label": "Frete médio por item",
            "value": brl(frete_medio),
            "help": "Média do frete cobrado",
        },
        {
            "label": "Peso tarifável médio",
            "value": f"{br(peso_medio, 2)} kg",
            "help": "Peso considerado na análise",
        },
        {
            "label": "Frete mediano por kg",
            "value": brl(frete_kg),
            "help": "Mediana de frete_por_kg_tarifavel",
        },
    ])

    amostra = d.sample(
        n=min(len(d), 6000),
        random_state=42,
    )

    secao("Relação entre características e frete")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.scatter(
            amostra,
            x="peso_tarifavel_kg",
            y="freight_value",
            opacity=0.45,
            labels={
                "peso_tarifavel_kg": "Peso tarifável (kg)",
                "freight_value": "Frete (R$)",
            },
            title="Peso tarifável x valor do frete",
            color_discrete_sequence=[BLUE],
        )

        mostrar(fig, altura=380)

    with col2:
        volume = amostra.dropna(
            subset=["volume_cm3"]
        )

        if not volume.empty:
            fig = px.scatter(
                volume,
                x="volume_cm3",
                y="freight_value",
                opacity=0.45,
                labels={
                    "volume_cm3": "Volume (cm³)",
                    "freight_value": "Frete (R$)",
                },
                title="Volume x valor do frete",
                color_discrete_sequence=[NAVY],
            )

            mostrar(fig, altura=380)
        else:
            st.info("Não há dados de volume suficientes.")

    secao("Frete por faixa de peso")

    d_faixa = d.dropna(
        subset=["faixa_peso"]
    ).copy()

    d_faixa["faixa_peso"] = pd.Categorical(
        d_faixa["faixa_peso"],
        categories=FAIXAS,
        ordered=True,
    )

    por_faixa = (
        d_faixa.groupby(
            "faixa_peso",
            observed=True,
        )
        .agg(
            itens=("freight_value", "size"),
            frete_medio=("freight_value", "mean"),
            peso_medio=("peso_tarifavel_kg", "mean"),
            frete_kg=("frete_por_kg_tarifavel", "median"),
            frete_relativo=("frete_relativo", "median"),
        )
        .reset_index()
    )

    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            por_faixa,
            x="faixa_peso",
            y="frete_medio",
            text_auto=".2f",
            labels={
                "faixa_peso": "Faixa de peso",
                "frete_medio": "Frete médio (R$)",
            },
            title="Frete médio por faixa de peso",
            color_discrete_sequence=[BLUE],
        )

        mostrar(fig, altura=380)

    with col2:
        fig = px.bar(
            por_faixa,
            x="faixa_peso",
            y="frete_kg",
            text_auto=".2f",
            labels={
                "faixa_peso": "Faixa de peso",
                "frete_kg": "Frete por kg (R$)",
            },
            title="Mediana do frete por kg em cada faixa",
            color_discrete_sequence=[NAVY],
        )

        mostrar(fig, altura=380)

    if not por_faixa.empty:
        secao("Frete relativo por faixa de peso")

        fig = px.bar(
            por_faixa,
            x="faixa_peso",
            y="frete_relativo",
            text_auto=".2f",
            labels={
                "faixa_peso": "Faixa de peso real",
                "frete_relativo": "Frete / mediana do grupo",
            },
            title="Mediana do frete relativo por faixa",
            color_discrete_sequence=[BLUE],
        )
        fig.add_hline(
            y=1,
            line_dash="dash",
            line_color=TEXT_MUTED,
            annotation_text="Mediana do grupo = 1",
        )
        mostrar(fig, altura=360)

    secao("Correlação entre variáveis")

    correlacoes = []

    for coluna, rotulo in ROTULOS.items():

        pares = d[
            [coluna, "freight_value"]
        ].dropna()

        if (
            len(pares) >= 2
            and pares[coluna].nunique() > 1
            and pares["freight_value"].nunique() > 1
        ):

            correlacao = pares[coluna].corr(
                pares["freight_value"],
                method="pearson",
            )

            if pd.notna(correlacao):
                correlacoes.append({
                    "Característica": rotulo,
                    "Correlação": correlacao,
                    "Interpretação": (
                        "Positiva" if correlacao > 0
                        else "Negativa" if correlacao < 0
                        else "Sem correlação linear"
                    ),
                })

    if correlacoes:

        corr_df = pd.DataFrame(correlacoes)

        fig = px.bar(
            corr_df,
            x="Correlação",
            y="Característica",
            orientation="h",
            color="Correlação",
            color_continuous_scale=[
                "#8DB4F0",
                "#1E63D6",
                "#0B1F3A",
            ],
            range_color=[-1, 1],
            title="Correlação de Pearson com o frete",
        )

        fig.add_vline(
            x=0,
            line_dash="dash",
            line_color=TEXT_MUTED,
        )

        fig.update_xaxes(range=[-1, 1])

        mostrar(fig, altura=330)

        tabela(
            corr_df.assign(
                Correlação=corr_df["Correlação"].map(
                    lambda x: br(x, 3)
                )
            )[
                [
                    "Característica",
                    "Correlação",
                    "Interpretação",
                ]
            ]
        )

    else:
        st.info(
            "Não foi possível calcular correlações com os dados disponíveis."
        )

    if not por_faixa.empty:

        maior_frete = por_faixa.loc[
            por_faixa["frete_medio"].idxmax()
        ]

        insight(
            f"A faixa de peso com maior frete médio é "
            f"<b>{maior_frete['faixa_peso']}</b>, com média de "
            f"<b>{brl(maior_frete['frete_medio'])}</b> por item. "
            f"A análise permite observar como o peso e as dimensões "
            f"estão associados ao custo de transporte."
        )

# ============================================================
# 7. PÁGINA 3 — FRETE POR REGIÃO E TIPO DE ROTA
# ============================================================

def pagina_politica(df):

    cabecalho(
        "Frete por região e tipo de rota",
        "Investigue os custos de frete por regiões de origem e destino, tipo de rota e faixa de peso.",
    )

    d = df.dropna(
        subset=[
            "regiao_cliente",
            "regiao_vendedor",
            "tipo_rota",
            "faixa_peso",
            "freight_value",
            "frete_mediano_grupo",
            "frete_relativo",
        ]
    ).copy()

    d = d[
        (d["freight_value"] >= 0)
        & (d["frete_mediano_grupo"] > 0)
        & (d["frete_relativo"] >= 0)
    ]

    if d.empty:
        st.warning("Não existem dados suficientes para esta análise.")
        return

    secao("Filtros da análise")

    col1, col2 = st.columns(2)

    with col1:
        regioes = ["Todas"] + opcao_todos(
            d["regiao_cliente"]
        )

        regiao = st.selectbox(
            "Região do cliente",
            regioes,
            key="regiao_cliente_rota",
        )

    with col2:
        rotas = ["Todas"] + opcao_todos(
            d["tipo_rota"]
        )

        rota = st.selectbox(
            "Tipo de rota",
            rotas,
            key="tipo_rota_analise",
        )

    col3, col4 = st.columns(2)

    with col3:
        regioes_vendedor = ["Todas"] + opcao_todos(
            d["regiao_vendedor"]
        )
        regiao_vendedor = st.selectbox(
            "Região do vendedor",
            regioes_vendedor,
            key="regiao_vendedor_rota",
        )

    with col4:
        faixas = ["Todas"] + [
            faixa for faixa in FAIXAS
            if faixa in d["faixa_peso"].unique()
        ]
        faixa = st.selectbox(
            "Faixa de peso real",
            faixas,
            key="faixa_peso_rota",
        )

    if regiao != "Todas":
        d = d[d["regiao_cliente"] == regiao]
    if rota != "Todas":
        d = d[d["tipo_rota"] == rota]
    if regiao_vendedor != "Todas":
        d = d[d["regiao_vendedor"] == regiao_vendedor]
    if faixa != "Todas":
        d = d[d["faixa_peso"] == faixa]

    if d.empty:
        st.warning("Nenhum item encontrado com os filtros selecionados.")
        return

    chaves_grupo = [
        "regiao_cliente",
        "regiao_vendedor",
        "tipo_rota",
        "faixa_peso",
    ]
    tamanhos_grupo = (
        d.groupby(chaves_grupo, observed=True)
        .size()
        .rename("itens")
        .reset_index()
    )
    maximo = max(1, int(tamanhos_grupo["itens"].max()))
    minimo = st.slider(
        "Quantidade mínima de itens por combinação",
        min_value=1,
        max_value=maximo,
        value=1,
        key="minimo_itens_rota",
    )
    grupos_validos = tamanhos_grupo.loc[
        tamanhos_grupo["itens"] >= minimo,
        chaves_grupo,
    ]
    d = d.merge(grupos_validos, on=chaves_grupo, how="inner")

    if d.empty:
        st.warning("Nenhuma combinação atende à quantidade mínima selecionada.")
        return

    itens = d[["order_id", "order_item_id"]].drop_duplicates().shape[0]
    pedidos = d["order_id"].nunique()
    frete_medio = d["freight_value"].mean()
    frete_relativo_mediano = d["frete_relativo"].median()

    secao("Indicadores principais")

    kpis([
        {
            "label": "Itens analisados",
            "value": inteiro(itens),
            "help": "Itens únicos no recorte",
        },
        {
            "label": "Pedidos analisados",
            "value": inteiro(pedidos),
            "help": "Pedidos únicos no recorte",
        },
        {
            "label": "Frete médio por item",
            "value": brl(frete_medio),
            "help": "Média de freight_value",
        },
        {
            "label": "Frete relativo mediano",
            "value": f"{br(frete_relativo_mediano, 2)}×",
            "help": "frete_relativo; 1× equivale à mediana do grupo",
        },
    ])

    por_regiao_rota = (
        d.groupby(
            ["regiao_cliente", "tipo_rota"],
            observed=True,
        )
        .agg(
            itens=("freight_value", "size"),
            frete_medio=("freight_value", "mean"),
            frete_relativo=("frete_relativo", "median"),
        )
        .reset_index()
    )

    por_regiao = (
        d.groupby(
            ["regiao_vendedor", "regiao_cliente"],
            observed=True,
        )
        .agg(
            itens=("freight_value", "size"),
            frete_relativo=("frete_relativo", "median"),
        )
        .reset_index()
    )

    por_peso_rota = (
        d.groupby(
            ["faixa_peso", "tipo_rota"],
            observed=True,
        )
        .agg(
            itens=("freight_value", "size"),
            frete_medio=("freight_value", "mean"),
            frete_mediano_grupo=("frete_mediano_grupo", "median"),
            frete_relativo=("frete_relativo", "median"),
        )
        .reset_index()
    )
    por_peso_rota["faixa_peso"] = pd.Categorical(
        por_peso_rota["faixa_peso"],
        categories=FAIXAS,
        ordered=True,
    )
    por_peso_rota = por_peso_rota.sort_values("faixa_peso")

    secao("Comportamento do frete por região e rota")

    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            por_regiao_rota,
            x="regiao_cliente",
            y="frete_relativo",
            color="tipo_rota",
            barmode="group",
            labels={
                "regiao_cliente": "Região",
                "frete_relativo": "Mediana do frete relativo",
                "tipo_rota": "Tipo de rota",
            },
            title="Frete relativo por região do cliente e rota",
            color_discrete_sequence=SERIES,
        )
        fig.add_hline(
            y=1,
            line_dash="dash",
            line_color=TEXT_MUTED,
        )

        mostrar(fig, altura=400)

    with col2:
        matriz = por_regiao.pivot(
            index="regiao_vendedor",
            columns="regiao_cliente",
            values="frete_relativo",
        )
        matriz = matriz.reindex(
            index=[r for r in REGIOES if r in matriz.index],
            columns=[r for r in REGIOES if r in matriz.columns],
        )
        if not matriz.empty:
            fig = px.imshow(
                matriz,
                text_auto=".2f",
                aspect="auto",
                color_continuous_scale=[
                    "#EAF1FB",
                    "#8DB4F0",
                    "#1E63D6",
                    "#0B1F3A",
                ],
                labels={
                    "x": "Região do cliente",
                    "y": "Região do vendedor",
                    "color": "Frete relativo mediano",
                },
                title="Frete relativo mediano: origem x destino",
            )
            mostrar(fig, altura=400)
        else:
            st.info(
                "Não há dados suficientes para montar o mapa regional."
            )

    secao("Comparação entre faixas de peso e rotas")

    fig = px.bar(
        por_peso_rota,
        x="faixa_peso",
        y="frete_relativo",
        color="tipo_rota",
        barmode="group",
        labels={
            "faixa_peso": "Faixa de peso real",
            "frete_relativo": "Mediana do frete relativo",
            "tipo_rota": "Tipo de rota",
        },
        title="Frete relativo por faixa de peso e tipo de rota",
        color_discrete_sequence=SERIES,
    )
    fig.add_hline(
        y=1,
        line_dash="dash",
        line_color=TEXT_MUTED,
    )
    mostrar(fig, altura=420)

    secao("Detalhamento dos grupos filtrados")

    ranking = (
        d.groupby(chaves_grupo, observed=True)
        .agg(
            itens=("freight_value", "size"),
            frete_medio=("freight_value", "mean"),
            frete_mediano_grupo=("frete_mediano_grupo", "median"),
            frete_relativo=("frete_relativo", "median"),
        )
        .reset_index()
        .sort_values("frete_relativo", ascending=False)
    )
    ranking["Frete médio"] = ranking["frete_medio"].map(brl)
    ranking["Mediana de referência"] = ranking["frete_mediano_grupo"].map(brl)
    ranking["Frete relativo mediano"] = ranking["frete_relativo"].map(
        lambda valor: f"{br(valor, 2)}×"
    )
    ranking["Itens"] = ranking["itens"].map(inteiro)
    tabela(
        ranking[
            [
                "regiao_vendedor",
                "regiao_cliente",
                "tipo_rota",
                "faixa_peso",
                "Itens",
                "Frete médio",
                "Mediana de referência",
                "Frete relativo mediano",
            ]
        ].rename(
            columns={
                "regiao_vendedor": "Região do vendedor",
                "regiao_cliente": "Região do cliente",
                "tipo_rota": "Tipo de rota",
                "faixa_peso": "Faixa de peso",
            }
        )
    )

    maior = por_regiao_rota.loc[
        por_regiao_rota["frete_relativo"].idxmax()
    ]
    insight(
        f"Neste recorte, a maior mediana do frete relativo aparece "
        f"para clientes da região <b>{maior['regiao_cliente']}</b> "
        f"na rota <b>{maior['tipo_rota']}</b>, em "
        f"<b>{br(maior['frete_relativo'], 2)}×</b> a mediana de "
        f"referência das combinações de rota e faixa de peso. "
        f"É uma comparação descritiva dos itens filtrados."
    )

# ============================================================
# 8. MENU LATERAL E NAVEGAÇÃO
# ============================================================

# [IA] registro 17
PAGINAS = {
    "Frete por estado": pagina_estado,
    "Peso, dimensões e frete": pagina_peso,
    "Frete por região e tipo de rota": pagina_politica,
}

with st.sidebar:

    st.markdown("## 📦 Análise de Frete")

    st.markdown("---")

    # Resumo simples, usando somente texto nativo.
    st.markdown("### Sobre o projeto")

    st.caption(
        "Dashboard para análise dos custos de frete "
        "do comércio eletrônico."
    )

    st.caption(
        "Investiga diferenças entre estados, "
        "peso dos produtos e tipos de rota."
    )

    st.caption(
        "Base: dados tratados do Olist."
    )

    st.markdown("---")

    escolha = st.radio(
        "Navegação",
        list(PAGINAS.keys()),
        label_visibility="collapsed",
    )

    st.markdown("---")

    st.caption("Projeto de Ciência de Dados")
    st.caption("Base analítica tratada")


# ============================================================
# 9. INICIALIZAÇÃO DO DASHBOARD
# ============================================================

# [IA] registro 17
if not DATA_PATH.exists():

    st.error("Arquivo de dados não encontrado.")

    st.markdown(
        f"""
        O dashboard procura automaticamente o arquivo:

        `{DATA_PATH}`

        Estrutura esperada:

        ```text
        Projeto/
        ├── app.py
        ├── requirements.txt
        └── dados/
            └── base_analitica.csv
        ```
        """
    )

    st.stop()


# [IA] registro 17
try:

    dados = carregar_dados(
        str(DATA_PATH),
        DATA_PATH.stat().st_mtime,
    )

except ValueError as erro:

    st.error(str(erro))
    st.stop()

except Exception as erro:

    st.error(
        f"Não foi possível carregar a base de dados: {erro}"
    )

    st.stop()


# [IA] registro 17
if dados.empty:

    st.warning("A base de dados está vazia.")
    st.stop()


# ============================================================
# 10. ABRIR A PÁGINA SELECIONADA
# ============================================================

# [IA] registro 17
PAGINAS[escolha](dados)
