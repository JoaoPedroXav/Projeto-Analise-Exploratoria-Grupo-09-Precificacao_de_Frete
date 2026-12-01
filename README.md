# Projeto-Analise-Exploratoria-Grupo-09 — Precificação de Frete

Projeto acadêmico desenvolvido em equipe para analisar os custos de frete em pedidos de comércio eletrônico, utilizando técnicas de Ciência de Dados, análise exploratória, tratamento de dados e visualização de informações.

Repositório: [GitHub](https://github.com/JoaoPedroXav/Projeto-Analise-Exploratoria-Grupo-09-Precificacao_de_Frete).

## 1. Integrantes e divisão das atividades

| Integrante | Responsabilidade |
|---|---|
| João Pedro Melo Xavier | Frente 1 — Exploração, limpeza e tratamento dos dados |
| Emanuel Cândido da Silva Lima | Frente 2 — Transformação dos dados e criação de variáveis |
| Ícaro Ryan Coelho Costa | Frente 3 — Integração e consolidação da base analítica |
| Artur Alves de Sousa | Frente 4 — Desenvolvimento do dashboard em Streamlit |
| Guilherme Mendes Ribeiro | Dicionário de dados e documentação do projeto |

## 2. Briefing recebido

O projeto foi desenvolvido a partir do **Briefing 4 — Área de Precificação de Frete**.

O desafio consiste em analisar os custos de frete de uma operação de comércio eletrônico, identificando padrões e fatores que influenciam sua composição. A análise busca fornecer informações que auxiliem a empresa a compreender a distribuição dos custos e identificar oportunidades de revisão de sua política de frete.

### Perguntas de negócio

O trabalho foi orientado por três perguntas principais:

1. **Em quais estados o frete representa uma parcela maior do valor dos pedidos?**
2. **O peso e as dimensões dos produtos ajudam a explicar o valor do frete cobrado?**
3. **Em quais regiões ou tipos de rota uma revisão da política de frete poderia gerar maior impacto?**

## 3. Dados utilizados

O projeto utiliza bases públicas do conjunto de dados da Olist, contendo informações sobre pedidos, itens, produtos, clientes e vendedores.

As principais bases utilizadas foram:

- Pedidos (`olist_orders_dataset.csv`);
- Itens dos pedidos (`olist_order_items_dataset.csv`);
- Produtos (`olist_products_dataset.csv`);
- Clientes (`olist_customers_dataset.csv`);
- Vendedores (`olist_sellers_dataset.csv`).

## 4. Processo de tratamento dos dados

O processo foi organizado em etapas para transformar as bases originais em uma base analítica adequada às perguntas de negócio.

As principais atividades realizadas foram:

1. **Exploração:** análise inicial das tabelas, identificação de colunas, tipos de dados, quantidade de registros e problemas de qualidade.
2. **Limpeza:** identificação e tratamento de valores ausentes, registros duplicados, inconsistências e valores inválidos.
3. **Integração:** relacionamento das tabelas por meio das chaves disponíveis, reunindo informações de pedidos, itens, produtos, clientes e vendedores.
4. **Transformação:** criação de variáveis derivadas para apoiar as análises, incluindo informações de peso, volume, rotas, faixas de peso e indicadores relacionados ao frete.
5. **Validação:** conferência da estrutura, consistência e granularidade dos dados, garantindo que as medidas fossem calculadas na unidade de análise adequada.
6. **Consolidação:** geração da base analítica utilizada no dashboard.

Durante as análises, foram respeitadas as diferenças entre os dados por pedido e os dados por item, evitando duplicidade na contabilização dos valores.

## 5. Principais desafios encontrados

Durante o desenvolvimento, alguns desafios exigiram atenção da equipe:

- Integrar diferentes tabelas sem gerar duplicidades ou perda de informações.
- Tratar valores ausentes e inconsistências sem comprometer a qualidade da base.
- Diferenciar análises realizadas por pedido daquelas realizadas por item.
- Criar variáveis que permitissem investigar a relação entre peso, dimensões, rotas e custos de frete.
- Definir métricas adequadas para comparar estados, regiões e características dos produtos.
- Transformar os resultados técnicos em visualizações claras e compreensíveis.
- Garantir que o dashboard apresentasse informações coerentes com as transformações e definições do dicionário de dados.

## 6. Dashboard e análises

Para apresentar os resultados, foi desenvolvido um dashboard interativo utilizando **Python, Streamlit e Plotly**.

O painel foi organizado em uma página principal e três páginas nativas do Streamlit:

### 6.1 Frete por estado

Apresenta indicadores e comparações entre estados, permitindo identificar onde o frete representa maior participação no valor dos pedidos.

### 6.2 Peso, dimensões e frete

Investiga a relação entre características físicas dos produtos e os custos de frete, utilizando indicadores, gráficos de dispersão e comparações por faixas de peso.

### 6.3 Volume e impacto regional

Relaciona quantidade de pedidos, custo total de frete e impacto proporcional do frete sobre o valor dos produtos, permitindo identificar grupos com volume relevante, custo concentrado ou alto comprometimento financeiro.

O dashboard conta com filtros interativos, indicadores, gráficos, tabelas e conclusões descritivas para facilitar a exploração dos resultados.

## 7. Como executar o projeto

1. Clone o repositório:

   ```bash
   git clone https://github.com/JoaoPedroXav/Projeto-Analise-Exploratoria-Grupo-09-Precificacao_de_Frete.git
   ```

2. Entre na pasta do projeto:

   ```bash
   cd Projeto-Analise-Exploratoria-Grupo-09-Precificacao_de_Frete
   ```

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

4. Inicie o dashboard:

   ```bash
   streamlit run app.py
   ```

Para abrir o dashboard, envie uma base tratada em CSV usando **Enviar base tratada (CSV)** na barra lateral. O arquivo precisa conter as colunas esperadas pelo painel e é mantido apenas na sessão, sem ser salvo no projeto.

## 8. Principais conclusões

A análise permite observar o comportamento dos custos de frete sob diferentes perspectivas, considerando a localização dos pedidos, as características dos produtos e as rotas entre clientes e vendedores.

As três dimensões analisadas ajudam a identificar diferenças regionais, investigar a relação entre características físicas dos produtos e valores cobrados e localizar combinações de regiões e rotas que merecem uma investigação mais aprofundada.

Os resultados devem ser utilizados como apoio à tomada de decisão, especialmente na identificação de possíveis oportunidades de revisão da política de frete. As associações encontradas não devem ser interpretadas isoladamente como relações de causalidade.

## 9. Tecnologias utilizadas

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Plotly
- Streamlit
- Jupyter Notebook
- Git e GitHub

---

**Projeto acadêmico de Ciência de Dados — Análise Exploratória e Precificação de Frete.**
