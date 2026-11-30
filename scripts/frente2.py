# [IA] registro 2 (gerado a partir do notebook frente2_transformacoes.ipynb; ver uso_de_ia.md)
"""Frente 2: transformações e feature engineering (Briefing 4, precificação de frete).

Módulo para o pipeline da frente 3. Uso:

    from frente2 import transformar
    tabela = transformar(base)   # base: uma linha por item, já limpa e unida

O código é o mesmo das funções do notebook frente2_transformacoes.ipynb, que mostra
cada etapa com resultados e gráficos. Se mudar uma função, mude nos dois lugares.
"""

import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler, StandardScaler


# Peso cubado: volume (cm³) / 6000, padrão da IATA adotado pelos Correios.
# Os Correios só usam o peso cubado quando ele passa de 10 kg (diário, entrada 2).
DIVISOR_CUBAGEM = 6000


LIMITE_CUBAGEM_KG = 10


# Casas decimais das colunas criadas, para o CSV final não crescer à toa
CASAS_DECIMAIS = 4


# UF -> região (IBGE)
REGIAO_POR_UF = {
    "AC": "Norte", "AP": "Norte", "AM": "Norte", "PA": "Norte",
    "RO": "Norte", "RR": "Norte", "TO": "Norte",
    "AL": "Nordeste", "BA": "Nordeste", "CE": "Nordeste", "MA": "Nordeste",
    "PB": "Nordeste", "PE": "Nordeste", "PI": "Nordeste", "RN": "Nordeste",
    "SE": "Nordeste",
    "DF": "Centro-Oeste", "GO": "Centro-Oeste", "MT": "Centro-Oeste",
    "MS": "Centro-Oeste",
    "ES": "Sudeste", "MG": "Sudeste", "RJ": "Sudeste", "SP": "Sudeste",
    "PR": "Sul", "RS": "Sul", "SC": "Sul",
}


# Listas fixas: garantem as mesmas colunas em qualquer recorte dos dados,
# mesmo que a amostra não tenha todas as regiões ou faixas
REGIOES = ["Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"]


TIPOS_ROTA = ["mesma UF", "mesma região", "entre regiões"]


# Faixas de peso real em kg. Cada faixa inclui o limite de cima: (0; 0,3], (0,3; 1] ...
LIMITES_PESO_KG = [0, 0.3, 1, 2, 5, 10, np.inf]


FAIXAS_PESO = ["até 300 g", "300 g a 1 kg", "1 a 2 kg", "2 a 5 kg", "5 a 10 kg", "acima de 10 kg"]


# Sufixo das colunas one-hot (sem acento nem espaço)
SUFIXOS = {
    "Norte": "norte", "Nordeste": "nordeste", "Centro-Oeste": "centro_oeste",
    "Sudeste": "sudeste", "Sul": "sul",
    "mesma UF": "mesma_uf", "mesma região": "mesma_regiao", "entre regiões": "entre_regioes",
}


# Colunas que a frente 2 usa da base da frente 1
COLUNAS_OBRIGATORIAS = [
    "order_id", "order_item_id", "price", "freight_value",
    "product_category_name", "product_weight_g",
    "product_length_cm", "product_height_cm", "product_width_cm",
    "customer_state", "seller_state",
]


def verificar_colunas(df):
    """Interrompe com uma mensagem clara se faltar alguma coluna necessária."""
    faltando = [c for c in COLUNAS_OBRIGATORIAS if c not in df.columns]
    if faltando:
        raise ValueError(f"Colunas ausentes na base: {faltando}")


def combinar_medidas(df, divisor=DIVISOR_CUBAGEM, limite=LIMITE_CUBAGEM_KG):
    """Técnica 1: cria volume, peso cubado e peso tarifável."""
    df = df.copy()
    df["volume_cm3"] = df["product_length_cm"] * df["product_height_cm"] * df["product_width_cm"]
    df["peso_cubado_kg"] = df["volume_cm3"] / divisor
    peso_real_kg = df["product_weight_g"] / 1000
    # Peso tarifável: o peso real. O cubado só vale quando passa do limite e do peso real
    # (ou quando passa do limite e o peso real está vazio).
    usa_cubado = (df["peso_cubado_kg"] > limite) & ~(peso_real_kg >= df["peso_cubado_kg"])
    df["peso_tarifavel_kg"] = peso_real_kg.where(~usa_cubado, df["peso_cubado_kg"])
    return df


def agregar_por_pedido(df):
    """Técnica 2: cria os totais do pedido, repetidos em cada item, e marca uma linha por pedido."""
    df = df.copy()
    grupo = df.groupby("order_id")
    df["qtd_itens_pedido"] = grupo["order_item_id"].transform("size")
    df["frete_pedido"] = grupo["freight_value"].transform("sum")
    df["valor_produtos_pedido"] = grupo["price"].transform("sum")
    df["valor_total_pedido"] = df["frete_pedido"] + df["valor_produtos_pedido"]
    # Vale 1 em uma única linha de cada pedido: filtrar por ela conta cada pedido uma vez
    df["linha_unica_pedido"] = (~df.duplicated("order_id")).astype(int)
    return df


def calcular_razoes(df):
    """Técnica 3: cria o peso do frete no pedido e o frete por kg tarifável."""
    df = df.copy()
    # where(> 0) troca denominador zero por vazio, para não gerar infinito
    total = df["valor_total_pedido"].where(df["valor_total_pedido"] > 0)
    peso = df["peso_tarifavel_kg"].where(df["peso_tarifavel_kg"] > 0)
    df["frete_pct_pedido"] = df["frete_pedido"] / total
    df["frete_por_kg_tarifavel"] = df["freight_value"] / peso
    return df


def mapear_rotas(df):
    """Técnica 4: cria as regiões do cliente e do vendedor e o tipo de rota."""
    df = df.copy()
    df["regiao_cliente"] = df["customer_state"].map(REGIAO_POR_UF)
    df["regiao_vendedor"] = df["seller_state"].map(REGIAO_POR_UF)
    mesma_uf = df["customer_state"] == df["seller_state"]
    mesma_regiao = df["regiao_cliente"] == df["regiao_vendedor"]
    tipo = np.select([mesma_uf, mesma_regiao], TIPOS_ROTA[:2], default=TIPOS_ROTA[2])
    df["tipo_rota"] = pd.Series(tipo, index=df.index, dtype="object")
    # Sem uma das UFs, ou com UF desconhecida, não há rota
    sem_rota = df["regiao_cliente"].isna() | df["regiao_vendedor"].isna()
    df.loc[sem_rota, "tipo_rota"] = np.nan
    return df


def criar_faixa_peso(df):
    """Técnica 5: cria as faixas de peso real."""
    df = df.copy()
    peso_kg = df["product_weight_g"] / 1000
    # Peso zero ou vazio fica sem faixa (o primeiro intervalo começa acima de 0)
    df["faixa_peso"] = pd.cut(peso_kg, bins=LIMITES_PESO_KG, labels=FAIXAS_PESO).astype("object")
    return df


def comparar_com_grupo(df):
    """Técnica 6: cria o frete relativo à mediana do grupo (tipo de rota e faixa de peso)."""
    df = df.copy()
    # Em uma amostra, a mediana é calculada só com os itens da amostra
    grupo = df.groupby(["tipo_rota", "faixa_peso"])["freight_value"]
    df["frete_mediano_grupo"] = grupo.transform("median")
    mediana = df["frete_mediano_grupo"].where(df["frete_mediano_grupo"] > 0)
    df["frete_relativo"] = df["freight_value"] / mediana
    return df


def codificar_one_hot(df, coluna, categorias, prefixo):
    """Uma coluna 0/1 para cada categoria da lista fixa."""
    df = df.copy()
    for categoria in categorias:
        df[f"{prefixo}_{SUFIXOS[categoria]}"] = (df[coluna] == categoria).astype(int)
    return df


def codificar_ordinal(df):
    """Faixa de peso em número, na ordem das faixas. Sem faixa, fica vazio."""
    df = df.copy()
    ordem = {faixa: i for i, faixa in enumerate(FAIXAS_PESO)}
    df["faixa_peso_ord"] = df["faixa_peso"].map(ordem).astype("float64")
    return df


def codificar_frequencia(df):
    """Categoria trocada pela proporção de itens que ela tem na base recebida."""
    df = df.copy()
    categoria = df["product_category_name"].fillna("nao_informado")
    df["categoria_freq"] = categoria.map(categoria.value_counts(normalize=True)).astype("float64")
    return df


def codificar(df):
    """Aplica as codificações one-hot, ordinal e por frequência."""
    df = codificar_one_hot(df, "tipo_rota", TIPOS_ROTA, "rota")
    df = codificar_one_hot(df, "regiao_cliente", REGIOES, "cliente")
    df = codificar_one_hot(df, "regiao_vendedor", REGIOES, "vendedor")
    df = codificar_ordinal(df)
    df = codificar_frequencia(df)
    return df


COLUNAS_ZSCORE = ["price", "freight_value", "product_weight_g"]


COLUNAS_MINMAX = ["product_length_cm", "product_height_cm", "product_width_cm", "frete_pct_pedido"]


def normalizar(df):
    """Valores vazios continuam vazios. Uma coluna constante vira 0."""
    df = df.copy()
    for coluna in COLUNAS_ZSCORE:
        valores = np.log1p(df[[coluna]].to_numpy(dtype="float64"))
        df[f"{coluna}_log_z"] = StandardScaler().fit_transform(valores)[:, 0]
    for coluna in COLUNAS_MINMAX:
        valores = df[[coluna]].to_numpy(dtype="float64")
        df[f"{coluna}_minmax"] = MinMaxScaler().fit_transform(valores)[:, 0]
    return df


CANDIDATOS = [
    "price", "product_weight_g", "volume_cm3", "peso_tarifavel_kg", "peso_cubado_kg",
    "product_length_cm", "product_height_cm", "product_width_cm",
    "qtd_itens_pedido", "categoria_freq", "faixa_peso_ord",
    "rota_mesma_uf", "rota_mesma_regiao", "rota_entre_regioes",
    "cliente_norte", "cliente_nordeste", "cliente_centro_oeste", "cliente_sudeste", "cliente_sul",
    "vendedor_norte", "vendedor_nordeste", "vendedor_centro_oeste", "vendedor_sudeste", "vendedor_sul",
    "product_name_lenght", "product_description_lenght", "product_photos_qty",
]


def relatorio_ausentes_cardinalidade(df):
    tabela = pd.DataFrame({
        "tipo": df.dtypes.astype(str),
        "ausentes_%": (df.isna().mean() * 100).round(2),
        "valores_distintos": df.nunique(),
    })
    # Identificadores (order_id, product_id, customer_unique_id...) não servem como atributo
    tabela["identificador"] = tabela.index.str.endswith("_id")
    return tabela.sort_values("ausentes_%", ascending=False)


def relatorio_variancia(df, limite_dominante=0.95):
    """A variância depois do MinMax encolhe quando há outliers (price é um exemplo),
    por isso o filtro usa a proporção do valor mais comum."""
    linhas = []
    for coluna in [c for c in CANDIDATOS if c in df.columns]:
        valores = df[coluna].dropna()
        if valores.empty:
            continue
        amplitude = valores.max() - valores.min()
        variancia = ((valores - valores.min()) / amplitude).var(ddof=0) if amplitude > 0 else 0.0
        dominante = valores.value_counts(normalize=True).iloc[0]
        linhas.append({
            "coluna": coluna,
            "variancia_minmax": variancia,
            "valor_dominante": dominante,
            "baixa_variancia": dominante >= limite_dominante,
        })
    return pd.DataFrame(linhas).sort_values("valor_dominante", ascending=False, ignore_index=True)


def relatorio_correlacao(df, limite=0.9):
    """Pares com correlação forte e qual deles sugerir descartar (o que vem depois na lista)."""
    colunas = [c for c in CANDIDATOS if c in df.columns]
    matriz = df[colunas].corr(method="spearman")
    linhas = []
    for i, manter in enumerate(colunas):
        for descartar in colunas[i + 1:]:
            valor = matriz.loc[manter, descartar]
            if abs(valor) >= limite:
                linhas.append({"manter": manter, "descartar": descartar, "spearman": valor})
    tabela = pd.DataFrame(linhas, columns=["manter", "descartar", "spearman"])
    return matriz, tabela.sort_values("spearman", key=abs, ascending=False, ignore_index=True)


COLUNAS_DESCARTADAS = [
    "vendedor_norte", "vendedor_centro_oeste", "vendedor_nordeste",            # baixa variância (entrada 12)
    "peso_cubado_kg",                                                          # mesma ordem do volume (entrada 13)
    "product_name_lenght", "product_description_lenght", "product_photos_qty",  # dados do anúncio (entrada 14)
]


def descartar_colunas(df, colunas=None):
    """Remove as colunas descartadas, ignorando as que não existirem."""
    colunas = COLUNAS_DESCARTADAS if colunas is None else colunas
    return df.drop(columns=colunas, errors="ignore")


def arredondar(df, colunas_originais, casas=CASAS_DECIMAIS):
    """Arredonda só as colunas decimais criadas pela frente 2."""
    df = df.copy()
    novas = [c for c in df.columns if c not in colunas_originais and pd.api.types.is_float_dtype(df[c])]
    df[novas] = df[novas].round(casas)
    return df


def transformar(df, divisor=DIVISOR_CUBAGEM, limite=LIMITE_CUBAGEM_KG, descartar=None, casas=CASAS_DECIMAIS):
    """Recebe a base limpa (uma linha por item) e devolve a tabela com os atributos novos.
    Não altera o DataFrame recebido."""
    verificar_colunas(df)
    colunas_originais = df.columns
    df = combinar_medidas(df, divisor, limite)
    df = agregar_por_pedido(df)
    df = calcular_razoes(df)
    df = mapear_rotas(df)
    df = criar_faixa_peso(df)
    df = comparar_com_grupo(df)
    df = codificar(df)
    df = normalizar(df)
    df = descartar_colunas(df, descartar)
    df = arredondar(df, colunas_originais, casas)
    return df
