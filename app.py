import streamlit as st

from dashboard_utils import aplicar_estilos, marca_sidebar


st.set_page_config(
    page_title="Painel de Fretes",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="auto",
)

aplicar_estilos()
marca_sidebar()

pagina_inicial = st.Page(
    "pages/0_Visao_geral.py",
    title="Visão geral",
    icon=":material/dashboard:",
    default=True,
)
pagina_estados = st.Page(
    "pages/1_Frete_por_estado.py",
    title="Custos por estado",
    icon=":material/location_on:",
)
pagina_produtos = st.Page(
    "pages/2_Peso_dimensoes_e_frete.py",
    title="Peso e dimensões",
    icon=":material/inventory_2:",
)
pagina_impacto = st.Page(
    "pages/3_Volume_e_impacto_regional.py",
    title="Volume e impacto",
    icon=":material/insights:",
)

pagina = st.navigation(
    [pagina_inicial, pagina_estados, pagina_produtos, pagina_impacto],
    position="hidden",
)

with st.sidebar:
    st.markdown("#### MENU")
    st.page_link(pagina_inicial, label="Visão geral", icon=":material/dashboard:")
    st.page_link(pagina_estados, label="Custos por estado", icon=":material/location_on:")
    st.page_link(pagina_produtos, label="Peso e dimensões", icon=":material/inventory_2:")
    st.page_link(pagina_impacto, label="Volume e impacto", icon=":material/insights:")

pagina.run()
