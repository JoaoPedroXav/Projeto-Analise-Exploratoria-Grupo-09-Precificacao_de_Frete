# Análise Exploratória de Dados — Precificação de Frete

Projeto acadêmico desenvolvido em equipe para investigar os custos de frete em pedidos de comércio eletrônico. O trabalho utiliza Python para exploração, limpeza, transformação e integração de dados, além de um dashboard interativo desenvolvido com Streamlit para apresentar os resultados.

**Repositório:** [Projeto-Analise-Exploratoria-Grupo4-Precificacao_de_Frete](https://github.com/JoaoPedroXav/Projeto-Analise-Exploratoria-Grupo4-Precificacao_de_Frete)

**Dashboard:** [Acessar aplicação no Streamlit](https://joaopedroxav-projeto-analise-exploratoria-grupo-09-p-app-opewie.streamlit.app/)

---

## 1. Integrantes

| Integrante | Responsabilidade |
|---|---|
| João Pedro Melo Xavier | Frente 1 — Exploração, limpeza e tratamento dos dados |
| Emanuel Cândido da Silva Lima | Frente 2 — Transformações e criação de variáveis |
| Ícaro Ryan Coelho Costa | Frente 3 — Integração, consolidação e validação da base analítica |
| Artur Alves de Sousa | Frente 4 — Desenvolvimento do dashboard em Streamlit |
| Guilherme Mendes Ribeiro | Dicionário de dados e documentação |

## 2. Contexto e objetivo

O projeto foi desenvolvido com base no **Briefing 4 — Área de Precificação de Frete**.

O objetivo é analisar os custos de entrega de uma operação de comércio eletrônico, identificando padrões relacionados à localização dos clientes, às características físicas dos produtos e às rotas entre vendedores e compradores.

A análise busca fornecer informações que ajudem a compreender a composição dos custos de frete e identificar regiões e situações que merecem atenção em uma possível revisão da política de cobrança.

### Perguntas de negócio

O desenvolvimento foi orientado por três perguntas:

1. Em quais estados o frete representa uma parcela maior do valor dos pedidos?
2. O peso e as dimensões dos produtos ajudam a explicar o valor do frete cobrado?
3. Em quais regiões ou tipos de rota uma revisão da política de frete poderia gerar maior impacto?

## 3. Base de dados

O projeto utiliza dados públicos do conjunto de dados da **Olist**, composto por informações de pedidos, itens, produtos, clientes e vendedores.

São utilizadas cinco bases:

| Arquivo | Informações |
|---|---|
| `olist_orders_dataset.csv` | Pedidos e datas de suas etapas |
| `olist_order_items_dataset.csv` | Itens, produtos, vendedores, preços e fretes |
| `olist_products_dataset.csv` | Categorias e características físicas dos produtos |
| `olist_customers_dataset.csv` | Dados dos clientes e localização |
| `olist_sellers_dataset.csv` | Dados dos vendedores e localização |

### Base analítica final

Após o processamento e a integração das informações, o pipeline gera o arquivo `dados/base_analitica.csv`.

Características da base consolidada:

- **110.197 linhas**, representando itens de pedidos entregues;
- **96.478 pedidos únicos**;
- **60 colunas**, sendo 26 originais e 34 derivadas;
- Aproximadamente **61,41 MB**.

Cada linha representa um item de pedido entregue. Por isso, os valores agregados por pedido devem ser contabilizados utilizando o indicador `linha_unica_pedido`, evitando somar repetidamente os mesmos totais.

## 4. Etapas de desenvolvimento

O trabalho foi dividido em quatro frentes técnicas e uma frente de documentação.

### Frente 1 — Exploração, limpeza e tratamento

Responsável: João Pedro Melo Xavier.

Etapa dedicada à análise inicial das cinco tabelas, identificação de problemas de qualidade e preparação dos dados para as etapas seguintes.

Entre as atividades estão:

- Análise da estrutura e dos tipos de dados;
- Verificação de duplicidades e chaves;
- Identificação e tratamento de valores ausentes;
- Padronização de informações;
- Tratamento de valores inválidos;
- Preparação da base no nível de item de pedido.

### Frente 2 — Transformações e criação de variáveis

Responsável: Emanuel Cândido da Silva Lima.

Etapa responsável pela criação de atributos que ampliam as possibilidades de análise dos custos de frete.

Entre as transformações implementadas estão:

- Cálculo do volume das embalagens;
- Cálculo do peso cubado e do peso tarifável;
- Agregações de valores por pedido;
- Cálculo da participação do frete no valor do pedido;
- Cálculo do frete por quilograma tarifável;
- Classificação de regiões e tipos de rota;
- Criação de faixas de peso;
- Codificação de variáveis categóricas;
- Normalização de atributos numéricos.

As transformações estão organizadas no notebook `notebooks/02_transformacoes.ipynb` e no módulo `scripts/frente2.py`.

### Frente 3 — Integração e consolidação

Responsável: Ícaro Ryan Coelho Costa.

Etapa que reúne os dados das cinco tabelas, reaproveita as regras de tratamento e as transformações desenvolvidas anteriormente e gera a base analítica final.

O pipeline está documentado em `notebooks/03_pipeline.ipynb`.

Também foram implementadas verificações de integridade, consistência das junções, preservação dos itens, validação das colunas e reprodutibilidade da execução.

O script `scripts/validar_frente3.py` executa validações automatizadas do pipeline, incluindo testes com diferentes tamanhos de amostra e conferência da base completa.

### Frente 4 — Dashboard e visualização

Responsável: Artur Alves de Sousa.

Etapa dedicada à construção de um painel interativo para facilitar a interpretação dos dados e apresentar as análises relacionadas às perguntas de negócio.

A aplicação utiliza Streamlit e Plotly, com navegação multipage nativa do Streamlit.

### Documentação

Responsável: Guilherme Mendes Ribeiro.

A documentação inclui o dicionário de dados e o registro das decisões tomadas durante o desenvolvimento:

- `documentos/dicionario_de_dados.md`
- `documentos/diario_de_decisoes.md`
- `documentos/uso_de_ia.md`

## 5. Dashboard

O dashboard foi organizado em quatro páginas:

### Visão geral

Apresenta um resumo da operação, com indicadores de pedidos entregues, total gasto com frete, frete médio por pedido e quantidade de estados atendidos.

Também permite acessar diretamente as três análises principais.

### Frete por estado

Compara os estados de destino considerando:

- Quantidade de pedidos;
- Frete total;
- Frete médio por pedido;
- Participação do frete no valor total do pedido.

A página permite filtrar o período, selecionar estados e definir uma quantidade mínima de pedidos para a comparação.

### Peso, dimensões e frete

Investiga a relação entre as características físicas dos produtos e os custos de entrega.

Apresenta:

- Relação entre peso tarifável e frete;
- Relação entre volume da embalagem e frete;
- Frete médio por faixa de peso;
- Frete mediano por quilograma tarifável.

A análise permite filtrar por categoria de produto e faixa de peso.

### Volume e impacto regional

Analisa a distribuição dos pedidos e dos custos considerando as regiões de destino e os tipos de rota.

Apresenta:

- Quantidade de pedidos por grupo;
- Custo total e médio de frete;
- Participação dos grupos no volume e no custo;
- Impacto mediano do frete no valor dos produtos;
- Comparação entre regiões de origem, destino e tipo de rota.

A página permite filtrar região de entrega, região de origem e tipo de rota, além de estabelecer uma quantidade mínima de pedidos por grupo.

## 6. Tecnologias utilizadas

| Tecnologia | Utilização |
|---|---|
| Python | Linguagem principal do projeto |
| Pandas | Manipulação, limpeza e análise dos dados |
| NumPy | Operações numéricas e transformações |
| Scikit-learn | Codificação e normalização de variáveis |
| Matplotlib | Visualizações durante as análises |
| Seaborn | Visualização exploratória |
| Plotly | Gráficos interativos do dashboard |
| Streamlit | Desenvolvimento da aplicação |
| Jupyter Notebook | Desenvolvimento e execução dos notebooks |
| Git e GitHub | Versionamento e colaboração |

## 7. Como executar o projeto

### 7.1. Clonar o repositório

```bash
git clone https://github.com/JoaoPedroXav/Projeto-Analise-Exploratoria-Grupo4-Precificacao_de_Frete.git
```

Entre na pasta:

```bash
cd Projeto-Analise-Exploratoria-Grupo4-Precificacao_de_Frete
```

### 7.2. Criar ambiente virtual

```bash
python -m venv .venv
```

Ative o ambiente virtual.

**Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 7.3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 7.4. Gerar a base analítica

Para executar o pipeline, disponibilize os cinco arquivos CSV originais da Olist na pasta:

```text
dados/brutos/
```

Os arquivos devem manter os nomes esperados pelo notebook:

```text
olist_orders_dataset.csv
olist_order_items_dataset.csv
olist_products_dataset.csv
olist_customers_dataset.csv
olist_sellers_dataset.csv
```

Abra e execute o notebook:

```text
notebooks/03_pipeline.ipynb
```

A execução completa gera o arquivo:

```text
dados/base_analitica.csv
```

O pipeline utiliza as rotinas de tratamento e transformação das frentes anteriores. A configuração padrão utiliza a base completa.

### 7.5. Executar o dashboard

Na raiz do projeto, execute:

```bash
streamlit run app.py
```

O Streamlit abrirá a aplicação no navegador e carregará automaticamente
`dados/base_analitica.csv`. A base oficial já está versionada no repositório.
Um CSV próprio pode ser enviado opcionalmente pela barra lateral em
**Substituir pela base própria (opcional)**; ele substitui a base oficial somente
nesta sessão e não é salvo no projeto.

### 7.6. Validar o pipeline

Com o ambiente configurado e os CSVs brutos disponíveis, execute:

```bash
python scripts/validar_frente3.py
python -m unittest -v test_dashboard.py
```

O validador executa o notebook em um kernel novo, testa recortes reproduzíveis
e confirma a exportação e a releitura de `dados/base_analitica.csv`.

## 8. Documentação adicional

Os documentos abaixo complementam a implementação e permitem acompanhar as decisões e a estrutura dos dados:

- [Dicionário de Dados](documentos/dicionario_de_dados.md) — descrição das colunas, tipos, origens, unidades e tratamentos aplicados.
- [Diário de Decisões](documentos/diario_de_decisoes.md) — histórico das decisões técnicas tomadas durante o desenvolvimento.
- [Uso de Inteligência Artificial](documentos/uso_de_ia.md) — registro da utilização de ferramentas de IA durante o projeto.

## 9. Principais desafios encontrados

Os desafios abaixo estão detalhados no [Diário de Decisões](documentos/diario_de_decisoes.md); o número de cada decisão aparece entre parênteses.

### 9.1. Problemas de qualidade nos dados brutos

- **Datas fora de ordem.** 1.382 pedidos têm etapas em ordem impossível, como aprovação depois do despacho ou despacho antes da compra. Como não dá para saber qual das datas está errada, nenhuma foi alterada: os pedidos foram mantidos e separados em uma lista para conferência (decisão 14).
- **Cidades com grafias diferentes.** Alguns vendedores tinham a cidade escrita de um jeito que não batia com o dos clientes da mesma região. Sem uma lista oficial de municípios, a correção usou os próprios dados: quando pelo menos três clientes com o mesmo prefixo de CEP e a mesma UF indicavam uma única cidade, o nome do vendedor foi trocado por ela. Foram 72 vendedores corrigidos e 21 divergências mantidas (decisão 16).
- **Pesos e medidas inválidos.** Quatro produtos tinham peso zero e dois não tinham nenhuma medida. Em vez de preencher com médias, esses valores ficaram vazios, e os 26 itens afetados ficam fora dos cálculos que dependem do peso (decisões 6 e 23).
- **Zeros à esquerda no CEP.** Lidos como número, prefixos como `01310` viravam `1310`. Os prefixos passaram a ser lidos como texto, e a releitura da base final confere isso (decisões 13 e 44).

### 9.2. Item ou pedido

A base tem uma linha por item, mas a primeira pergunta trata do valor total do pedido, e 9.635 pedidos têm mais de um item. Somar ou tirar a média direto na tabela contaria o mesmo pedido várias vezes. A solução foi calcular os totais de cada pedido, repetidos em todos os seus itens, e marcar uma única linha por pedido com a coluna `linha_unica_pedido`. O painel usa essa marca nas contas por pedido (decisão 21).

### 9.3. Qual conta mede a parcela do frete

A participação do frete no valor do pedido muda conforme a conta: 21,3% pela média por item, 20,9% pela média por pedido, 18,3% pela mediana por pedido e 14,3% somando todos os fretes e dividindo pela soma dos valores. Entre a média por pedido e a soma sobre soma, 20 das 27 UFs mudam de posição no ranking. A equipe escolheu calcular por pedido e resumir cada estado pela mediana: assim cada pedido conta uma vez, os pedidos caros não pesam mais que os outros, e os 879 pedidos em que o frete passa de 60% do total não puxam o resultado (decisão 25).

### 9.4. Peso cubado

Para que caixas grandes e leves não parecessem baratas de entregar, foi criado o peso cubado (volume ÷ 6.000). Na primeira versão, ele substituía o peso real sempre que era maior, o que acontecia em 67,4% dos itens: quase todo produto pequeno passava a "pesar" mais do que pesa. Pela regra dos Correios, o peso cubado só é cobrado acima de 10 kg. Com esse limite, ele passou a valer em 2.722 itens (2,5%), e não em 74.285 (decisão 22).

### 9.5. Valores extremos e distribuições assimétricas

Os fretes muito altos são justamente o que o cliente quer investigar, então nenhum outlier foi excluído (10,77% dos fretes estão fora do intervalo do IQR). Manter os extremos teve efeitos em outras etapas:

- o frete por kg chega a R$ 19.800 em um item de 2 g, provavelmente com peso cadastrado errado; por isso essa coluna é resumida pela mediana, e não pela média (decisão 24);
- o MinMax direto espremia quase todos os preços perto de zero; preço, frete e peso passaram por `log1p` antes do z-score (decisão 31);
- pela variância depois do MinMax, o preço, que é essencial, seria descartado; o critério de baixa variância passou a ser o valor mais comum ocupar 95% ou mais das linhas (decisão 32).

### 9.6. Grupos pequenos demais para comparar

As rotas entre o estado do vendedor e o do cliente formam 412 combinações, e 280 delas têm menos de 30 itens. Comparar fretes nesses grupos daria resultados instáveis. As UFs foram agrupadas nas regiões do IBGE, e as rotas em três tipos: mesma UF, mesma região e entre regiões. O frete relativo compara cada item com a mediana do seu grupo de tipo de rota e faixa de peso, e o menor desses grupos tem 1.387 itens (decisões 26 e 28).

### 9.7. Pipeline que funciona em qualquer amostra

Na apresentação, o pipeline roda ao vivo sobre uma amostra. Amostras pequenas revelaram falhas que a base completa escondia:

- o one-hot criava colunas diferentes conforme as categorias presentes (com 200 pedidos aparecem só 19 UFs de cliente); as colunas passaram a vir de listas fixas (decisão 30);
- sortear itens soltos cortava pedidos ao meio e gerava totais parciais; a amostra passou a ser sorteada por pedido, com semente fixa (decisão 42);
- a correção das cidades dava erro de tipo quando a amostra não tinha nenhuma cidade a corrigir; o resultado passou a ser convertido para texto antes do preenchimento (registro 15 do [uso de IA](documentos/uso_de_ia.md));
- os filtros deslizantes do painel quebravam quando os dados filtrados tinham um único valor; foram criados limites seguros para eles (registro 16 do uso de IA).

O script `scripts/validar_frente3.py` testa amostras de 1, 50, 200 e 1.000 pedidos, recortes sem nenhuma cidade a corrigir e a base completa.

### 9.8. Integração entre as frentes

Cada frente dependia da saída da anterior, então uma mudança em uma etapa afetava as seguintes:

- cada integrante trabalhava com caminhos próprios (Google Drive no Colab, pastas locais, VS Code); o pipeline passou a receber a pasta dos dados e o caminho da saída como configuração (decisão 37);
- o notebook de limpeza misturava tratamento, exploração e gráficos; o pipeline reaproveita só o tratamento, e a Frente 2 virou o módulo `scripts/frente2.py`. A comparação automática encontrou valores idênticos nas 60 colunas (decisões 38 e 41);
- a base limpa mudou de versão durante o projeto, com a correção das cidades, a separação das datas inconsistentes e a junção das tabelas; a Frente 2 foi executada de novo e os números do diário foram atualizados;
- a reorganização das pastas do repositório (de `frentes/` para `notebooks/`, `scripts/` e `documentos/`) quebrou as importações do pipeline, que tiveram de ser ajustadas.

### 9.9. Tamanho da base e publicação do painel

Com todas as colunas novas em precisão total, o CSV final chegaria a 74,5 MB, perto do limite de 100 MB do enunciado. As colunas criadas pela Frente 2 foram arredondadas para quatro casas decimais, e a base ficou com 61,4 MB (decisão 35). Depois da publicação, o painel no Streamlit Community Cloud continuou rodando uma versão antiga, sem a base, até o app ser reiniciado.


## 10. Considerações finais

O projeto reúne diferentes etapas do processo de Ciência de Dados, desde a exploração e preparação das informações até a integração das bases e apresentação dos resultados em um dashboard interativo.

As análises permitem observar os custos de frete por estado, investigar sua relação com as características físicas dos produtos e comparar o volume e o impacto financeiro entre regiões e tipos de rota.

O dashboard funciona como uma ferramenta de exploração dos dados, permitindo aplicar filtros e comparar diferentes recortes da operação. As relações identificadas são descritivas e devem ser interpretadas considerando as características e limitações da base utilizada.

---

**Projeto acadêmico — Ciência de Dados | Briefing 4: Área de Precificação de Frete.**
