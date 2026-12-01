from io import BytesIO
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st


NAVY = "#0B1F3A"
BLUE = "#1E63D6"
TEXT_MUTED = "#5B6B82"
GRID = "#E3EAF3"
GREEN = "#18794E"
ORANGE = "#D97706"

SERIES = [NAVY, BLUE, "#4C8BF5", "#9CC0F7", "#2C4A72", "#B8CFEE"]
FAIXAS = [
    "até 300 g",
    "300 g a 1 kg",
    "1 a 2 kg",
    "2 a 5 kg",
    "5 a 10 kg",
    "acima de 10 kg",
]
REGIOES = ["Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"]

CAMINHO_BASE_PADRAO = Path(__file__).resolve().parent / "dados" / "base_analitica.csv"

COLUNAS = [
    "order_id", "order_item_id", "order_purchase_timestamp", "price",
    "freight_value", "product_category_name", "product_weight_g",
    "product_length_cm", "product_height_cm", "product_width_cm",
    "volume_cm3", "peso_tarifavel_kg", "customer_state", "seller_state",
    "regiao_cliente", "tipo_rota", "faixa_peso", "frete_pedido",
    "valor_produtos_pedido", "valor_total_pedido", "linha_unica_pedido",
    "qtd_itens_pedido", "frete_pct_pedido", "frete_por_kg_tarifavel",
    "regiao_vendedor", "frete_mediano_grupo", "frete_relativo",
]


def br(valor, casas=0):
    if pd.isna(valor):
        return "—"
    return f"{valor:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def brl(valor):
    return "—" if pd.isna(valor) else f"R$ {br(valor, 2)}"


def pct(valor):
    return "—" if pd.isna(valor) else f"{br(valor * 100, 2)}%"


def inteiro(valor):
    return "—" if pd.isna(valor) else br(valor, 0)


def aplicar_estilos():
    st.markdown(
        """
        <style>
        :root {
            --ink: #172B4D;
            --muted: #64748B;
            --blue: #1769AA;
            --canvas: #F4F7FA;
            --line: #E1E8EF;
        }
        .stApp { background: var(--canvas); color: var(--ink); }
        [data-testid="stHeader"] { background: transparent; }
        .block-container { max-width: 1360px; padding: 2.2rem 3rem 3.5rem; }
        [data-testid="stSidebar"] { background: #FFFFFF; border-right: 1px solid var(--line); }
        [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] h3, [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] span { color: var(--ink); }
        [data-testid="stSidebar"] [data-testid="stCaptionContainer"] { color: var(--muted); }
        [data-testid="stSidebar"] nav a { border-radius: 9px; margin: 2px 0; }
        [data-testid="stSidebar"] nav a:hover { background: #EDF4FA; }
        [data-testid="stSidebar"] nav a[aria-current="page"] { background: #E7F1F8; }
        [data-testid="stSidebar"] nav a[aria-current="page"] p { color: var(--blue); font-weight: 700; }
        [data-testid="stSidebar"] hr { border-color: var(--line); }
        [data-testid="stSidebar"] label { color: #334155 !important; font-size: 0.82rem; font-weight: 600; }
        [data-testid="stSidebar"] input,
        [data-testid="stSidebar"] [data-baseweb="select"] > div { background: #FFFFFF !important; color: var(--ink) !important; }
        [data-testid="stSidebar"] [data-baseweb="select"] span,
        [data-testid="stSidebar"] [data-baseweb="select"] input,
        [data-testid="stSidebar"] [data-baseweb="select"] svg { color: var(--ink) !important; fill: var(--ink); }
        .sidebar-brand { padding: 0.8rem 0 1rem; }
        .sidebar-brand-mark { display: inline-flex; align-items: center; justify-content: center;
            width: 38px; height: 38px; margin-bottom: 0.8rem; border-radius: 11px;
            background: #E6F1F8; color: #1769AA; font-size: 20px; }
        .sidebar-brand-name { color: var(--ink); font-size: 15px; font-weight: 800; line-height: 1.3; }
        .sidebar-brand-note { color: var(--muted); font-size: 11px; margin-top: 4px; }
        .page-header { margin: 0 0 1.5rem; padding-bottom: 1.2rem; border-bottom: 1px solid var(--line); }
        .page-kicker { color: var(--blue); font-size: 10px; font-weight: 800; letter-spacing: 0.13em; text-transform: uppercase; margin-bottom: 0.5rem; }
        .page-title { color: var(--ink); font-size: clamp(26px, 3vw, 35px); line-height: 1.12; font-weight: 750; margin-bottom: 0.55rem; }
        .page-subtitle { color: var(--muted); font-size: 14px; line-height: 1.6; max-width: 780px; }
        .section-title { color: var(--ink); font-size: 16px; font-weight: 750; margin: 1.8rem 0 0.85rem; }
        .kpi-card { height: 100%; min-height: 116px; padding: 17px 18px; background: #FFFFFF;
            border: 1px solid var(--line); border-radius: 11px; box-shadow: 0 4px 12px rgba(23,43,77,.035); }
        .kpi-card.accent { border-top: 3px solid var(--blue); }
        .kpi-label { color: var(--muted); font-size: 12px; font-weight: 650; margin-bottom: 0.55rem; }
        .kpi-value { color: var(--ink); font-size: clamp(20px, 2vw, 25px); line-height: 1.2; font-weight: 800; overflow-wrap: anywhere; }
        .kpi-help { color: #8795A7; font-size: 11px; line-height: 1.4; margin-top: 0.5rem; }
        .insight-box { background: #FFFFFF; border: 1px solid #DCE7F0; border-left: 4px solid var(--blue);
            border-radius: 9px; padding: 15px 18px; color: #334155; line-height: 1.7; margin: 1rem 0; }
        .welcome-panel { background: #173B5E; border-radius: 15px; padding: clamp(24px, 4vw, 42px);
            color: #FFFFFF; margin: 0.4rem 0 1.5rem; }
        .welcome-panel .welcome-eyebrow { color: #B8D7EA; font-size: 10px; letter-spacing: .14em; font-weight: 800; margin-bottom: 12px; }
        .welcome-panel h2 { color: #FFFFFF; font-size: clamp(23px, 3.3vw, 34px); line-height: 1.2; max-width: 750px; margin: 0 0 10px; }
        .welcome-panel p { color: #E2EDF5; font-size: 14px; max-width: 730px; line-height: 1.65; margin: 0; }
        .analysis-card { box-sizing: border-box; height: 100%; min-height: 190px; background: #FFFFFF;
            border: 1px solid var(--line); border-radius: 12px; padding: 19px; box-shadow: 0 4px 12px rgba(23,43,77,.035); }
        .analysis-card-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
        .analysis-card-icon { display: inline-flex; align-items: center; justify-content: center; width: 38px; height: 38px;
            border-radius: 10px; background: #EDF4F8; font-size: 18px; }
        .analysis-card-number { color: #A0ADBA; font-size: 11px; font-weight: 800; letter-spacing: .08em; }
        .analysis-card h3 { color: var(--ink); font-size: 16px; margin: 0 0 8px; }
        .analysis-card p { color: var(--muted); font-size: 12px; line-height: 1.6; margin: 0; }
        div[data-testid="stPageLink"] { margin-top: 0.55rem; }
        [data-testid="stSidebar"] div[data-testid="stPageLink"] a { color: #334155; font-weight: 650; border: 0; background: transparent; }
        [data-testid="stSidebar"] div[data-testid="stPageLink"] a:hover { background: #EDF4F8; color: var(--blue); }
        [data-testid="stSidebar"] div[data-testid="stPageLink"] a[aria-current="page"] { background: #E7F1F8; color: var(--blue); }
        .main div[data-testid="stPageLink"] a { color: var(--blue); font-weight: 700; border: 1px solid #D8E5EF; background: #FFFFFF; }
        .main div[data-testid="stPageLink"] a:hover { border-color: #9BBBD2; background: #F7FAFC; }
        div[data-testid="stPlotlyChart"], div[data-testid="stDataFrame"] { background: #FFFFFF; border: 1px solid var(--line); border-radius: 11px; }
        [data-testid="stDataFrame"] { padding: 2px; }
        [data-testid="stAlert"] { border-radius: 9px; }
        [data-testid="stMetric"] { background: #FFFFFF; border: 1px solid var(--line); border-radius: 10px; padding: 14px; }
        @media (max-width: 900px) {
            .block-container { padding: 1.4rem 1.25rem 2.5rem; }
            .kpi-card { min-height: 102px; padding: 14px; }
        }
        @media (max-width: 600px) {
            .block-container { padding: 1.1rem 1rem 2rem; }
            .page-header { margin-bottom: 1rem; }
            .welcome-panel { border-radius: 12px; }
            .analysis-card { min-height: 160px; }
        }
        #MainMenu, footer { visibility: hidden; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def configurar_pagina(titulo, subtitulo):
    aplicar_estilos()


def marca_sidebar():
    with st.sidebar:
        st.markdown(
            """
            <div class="sidebar-brand">
                <div class="sidebar-brand-mark">📦</div>
                <div class="sidebar-brand-name">Painel de Fretes</div>
                <div class="sidebar-brand-note">Custos e operação de entrega</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.divider()
        st.markdown("#### DADOS")
        if CAMINHO_BASE_PADRAO.is_file():
            st.caption("Base oficial: `dados/base_analitica.csv`")
        else:
            st.warning("A base oficial não foi encontrada.")
        st.file_uploader(
            "Substituir pela base própria (opcional)",
            type=["csv"],
            key="base_tratada_upload",
            help="Se enviado, este CSV substitui temporariamente a base oficial nesta sessão.",
        )


@st.cache_data(show_spinner="Carregando base de dados...")
def carregar_dados(arquivo):
    if isinstance(arquivo, (bytes, bytearray)):
        df = pd.read_csv(BytesIO(bytes(arquivo)))
    else:
        df = pd.read_csv(arquivo)
    faltantes = [coluna for coluna in COLUNAS if coluna not in df.columns]
    if faltantes:
        raise ValueError("Colunas não encontradas: " + ", ".join(faltantes))
    df = df[COLUNAS].copy()
    df["order_purchase_timestamp"] = pd.to_datetime(df["order_purchase_timestamp"], errors="coerce")
    numericas = [
        "price", "freight_value", "product_weight_g", "product_length_cm",
        "product_height_cm", "product_width_cm", "volume_cm3",
        "peso_tarifavel_kg", "frete_pedido", "valor_produtos_pedido",
        "valor_total_pedido", "linha_unica_pedido", "qtd_itens_pedido",
        "frete_pct_pedido", "frete_por_kg_tarifavel", "frete_mediano_grupo",
        "frete_relativo",
    ]
    for coluna in numericas:
        df[coluna] = pd.to_numeric(df[coluna], errors="coerce")
    df[numericas] = df[numericas].replace([np.inf, -np.inf], np.nan)
    return df


def obter_dados():
    arquivo_enviado = st.session_state.get("base_tratada_upload")
    if arquivo_enviado is None:
        if not CAMINHO_BASE_PADRAO.is_file():
            st.error(
                "Base oficial não encontrada em "
                "`dados/base_analitica.csv`. Gere o pipeline ou envie um CSV pela barra lateral."
            )
            st.stop()
        origem = CAMINHO_BASE_PADRAO
        nome_origem = CAMINHO_BASE_PADRAO.name
    else:
        origem = arquivo_enviado.getvalue()
        nome_origem = arquivo_enviado.name

    try:
        return carregar_dados(origem)
    except (UnicodeDecodeError, pd.errors.ParserError, ValueError, FileNotFoundError) as erro:
        st.error(f"Não foi possível carregar '{nome_origem}': {erro}")
        st.stop()


def cabecalho(titulo, subtitulo, secao_atual="Visão geral"):
    st.markdown(
        f'<div class="page-header"><div class="page-kicker">{secao_atual}</div>'
        f'<div class="page-title">{titulo}</div>'
        f'<div class="page-subtitle">{subtitulo}</div></div>',
        unsafe_allow_html=True,
    )


def secao(titulo):
    st.markdown(f'<div class="section-title">{titulo}</div>', unsafe_allow_html=True)


def kpis(itens):
    colunas = st.columns(len(itens))
    for coluna, item in zip(colunas, itens):
        with coluna:
            st.markdown(
                f'<div class="kpi-card accent"><div class="kpi-label">{item["label"]}</div>'
                f'<div class="kpi-value">{item["value"]}</div>'
                f'<div class="kpi-help">{item.get("help", "")}</div></div>',
                unsafe_allow_html=True,
            )


def insight(texto):
    st.markdown(f'<div class="insight-box">{texto}</div>', unsafe_allow_html=True)


def mostrar(fig, altura=360):
    fig.update_layout(
        height=altura, template="plotly_white",
        font=dict(family="Inter", color=TEXT_MUTED, size=11),
        title_font=dict(color=NAVY, size=15),
        paper_bgcolor="white", plot_bgcolor="white",
        autosize=True,
        margin=dict(l=25, r=20, t=52, b=28),
        legend_title_text="",
        hoverlabel=dict(bgcolor="white", bordercolor=GRID, font_size=12),
    )
    fig.update_xaxes(showgrid=False, linecolor=GRID, ticks="", title_standoff=10)
    fig.update_yaxes(showgrid=True, gridcolor=GRID, zeroline=False, ticks="", title_standoff=10)
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False, "responsive": True})


def tabela(df, altura=350):
    st.dataframe(df, width="stretch", hide_index=True, height=altura)


def opcao_todos(serie):
    return sorted(serie.dropna().astype(str).unique().tolist())


def limites_slider(valores):
    """Retorna limites seguros para um slider. Base pequena nunca gera intervalo igual inválido."""
    serie = pd.Series(valores).dropna()
    if serie.empty:
        return None
    minimo = int(max(1, serie.min()))
    maximo = int(max(minimo, serie.max()))
    return minimo, maximo


def slider_minimo(titulo, valores, key):
    limites = limites_slider(valores)
    if limites is None:
        st.caption("Não há valores suficientes para este filtro.")
        return 1
    minimo, maximo = limites
    if minimo == maximo:
        st.caption(f"{titulo}: {minimo}")
        return minimo
    return st.slider(
        titulo,
        min_value=minimo,
        max_value=maximo,
        value=minimo,
        key=key,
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
    return df[(df[coluna].dt.date >= inicio) & (df[coluna].dt.date <= fim)]
