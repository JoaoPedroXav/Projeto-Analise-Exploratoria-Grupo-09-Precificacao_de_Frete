# Dicionário final da Frente 3 — Anexo C

Tabela real: `dados/frente_3/base_analitica.csv`. Cada linha representa um item de
pedido entregue, com chave `(order_id, order_item_id)`. São 26 colunas originais
e 34 derivadas. O tipo observado abaixo é o do DataFrame antes da exportação;
CSV não armazena tipos. A Frente 4 deve ler identificadores e CEPs como texto.

As descrições das derivadas foram reaproveitadas de `frentes/frente2/dicionario_frente2.md`;
as originais foram acrescentadas pela Frente 3. O notebook verifica cobertura
exata das 60 colunas e exporta este conteúdo também em `.dicionario.csv`.
Os anexos originais devem ser conferidos pela equipe.

`peso_cubado_kg` é intermediário descartado: `volume_cm3 / 6000`.
`peso_tarifavel_kg` usa `product_weight_g / 1000`, substituído pelo cubado
somente se o cubado superar 10 kg e o peso real (ou este estiver ausente).
Trata-se de hipótese de cálculo herdada, não de peso de cobrança observado.
`frete_pct_pedido` é fração de 0 a 1; para exibir percentual multiplique por 100.
Totais por pedido se repetem nos itens: filtre `linha_unica_pedido == 1` para
resumir pedidos, antes de filtros por produto ou vendedor.

| Coluna | Tipo | Origem | Descrição | Tratamento aplicado | Tipo observado |
|---|---|---|---|---|---|
| order_id | string | orders.order_id / items.order_id | Identificador do pedido; texto. | Chave de junção; preservada. | string |
| order_item_id | int64 | items.order_item_id | Sequência do item no pedido; inteiro. | Conversão numérica; chave composta com order_id. | int64 |
| product_id | string | items.product_id / products.product_id | Identificador do produto; texto. | Chave de junção; preservada. | string |
| seller_id | string | items.seller_id / sellers.seller_id | Identificador do vendedor; texto. | Chave de junção; preservada. | string |
| shipping_limit_date | datetime64[us] | items.shipping_limit_date | Prazo de envio; data/hora sem fuso informado. | to_datetime; erro vira NaT; cronologia preservada. | datetime64[us] |
| price | float64 | items.price | Preço do item em R$. | Numérico; não positivo vira nulo; extremos mantidos. | float64 |
| freight_value | float64 | items.freight_value | Frete do item em R$. | Numérico; negativo vira nulo; zero/extremos mantidos. | float64 |
| customer_id | string | orders.customer_id / customers.customer_id | Identificador do cliente no pedido; texto. | Chave de junção; preservada. | string |
| order_status | string | orders.order_status | Status do pedido; texto. | Strip, minúsculas; saída somente delivered. | string |
| order_purchase_timestamp | datetime64[us] | orders.order_purchase_timestamp | Compra; data/hora sem fuso informado. | to_datetime; erro vira NaT; cronologia preservada. | datetime64[us] |
| order_approved_at | datetime64[us] | orders.order_approved_at | Aprovação; data/hora sem fuso informado. | to_datetime; erro vira NaT; cronologia preservada. | datetime64[us] |
| order_delivered_carrier_date | datetime64[us] | orders.order_delivered_carrier_date | Despacho; data/hora sem fuso informado. | to_datetime; erro vira NaT; cronologia preservada. | datetime64[us] |
| order_delivered_customer_date | datetime64[us] | orders.order_delivered_customer_date | Entrega; data/hora sem fuso informado. | to_datetime; erro vira NaT; cronologia preservada. | datetime64[us] |
| order_estimated_delivery_date | datetime64[us] | orders.order_estimated_delivery_date | Previsão de entrega; data/hora sem fuso informado. | to_datetime; erro vira NaT; cronologia preservada. | datetime64[us] |
| product_category_name | string | products.product_category_name | Categoria do produto; texto. | Strip, minúsculas; ausente vira sem_categoria; sufixo _2 mantido. | string |
| product_weight_g | float64 | products.product_weight_g | Peso em g. | Numérico; não positivo vira nulo; sem imputação/corte de extremos. | float64 |
| product_length_cm | float64 | products.product_length_cm | Dimensão da embalagem em cm. | Numérico; não positivo vira nulo; sem imputação/corte de extremos. | float64 |
| product_height_cm | float64 | products.product_height_cm | Dimensão da embalagem em cm. | Numérico; não positivo vira nulo; sem imputação/corte de extremos. | float64 |
| product_width_cm | float64 | products.product_width_cm | Dimensão da embalagem em cm. | Numérico; não positivo vira nulo; sem imputação/corte de extremos. | float64 |
| customer_unique_id | string | customers.customer_unique_id | Identificador único do cliente; texto. | Preservado; não define a chave do pedido. | string |
| customer_zip_code_prefix | string | customers.customer_zip_code_prefix | Prefixo do CEP; texto de cinco dígitos. | Strip, retira .0, zfill(5); formato inválido vira nulo. | string |
| customer_city | string | customers.customer_city | Cidade; texto. | Strip, minúsculas. | string |
| customer_state | object | customers.customer_state | UF de destino. | Strip, maiúsculas; sigla desconhecida vira nulo. | object |
| seller_zip_code_prefix | string | sellers.seller_zip_code_prefix | Prefixo do CEP; texto de cinco dígitos. | Strip, retira .0, zfill(5); formato inválido vira nulo. | string |
| seller_city | string | sellers.seller_city | Cidade; texto. | Strip, minúsculas. Correção por CEP/UF com >=3 clientes e uma cidade; nomes conhecidos preservados. | string |
| seller_state | object | sellers.seller_state | UF de origem. | Strip, maiúsculas; sigla desconhecida vira nulo. | object |
| volume_cm3 | float | product_length_cm, product_height_cm, product_width_cm | Volume da embalagem do produto em cm³. | Produto das três dimensões. | float64 |
| peso_tarifavel_kg | float | product_weight_g, peso_cubado_kg | Peso usado na cobrança do frete, em kg: o real, ou o cubado quando passa do limite e do peso real. | Cubado só acima de 10 kg; peso real vazio com cubado abaixo do limite fica vazio. | float64 |
| qtd_itens_pedido | int | order_id, order_item_id | Quantidade de itens do pedido. | Contagem por order_id. | int64 |
| frete_pedido | float | order_id, freight_value | Frete total do pedido, em R$. | Soma por order_id. | float64 |
| valor_produtos_pedido | float | order_id, price | Valor dos produtos do pedido, em R$. | Soma por order_id. | float64 |
| valor_total_pedido | float | frete_pedido, valor_produtos_pedido | Valor total pago no pedido, em R$. | Soma das duas colunas. | float64 |
| linha_unica_pedido | int | order_id | 1 em uma única linha de cada pedido; 0 nas demais. | Primeira ocorrência de cada order_id. | int64 |
| frete_pct_pedido | float | frete_pedido, valor_total_pedido | Parcela do valor total do pedido que é frete (0 a 1). | Razão; total zero fica vazio. | float64 |
| frete_por_kg_tarifavel | float | freight_value, peso_tarifavel_kg | Frete do item por kg tarifável, em R$/kg. | Razão; peso zero fica vazio. | float64 |
| regiao_cliente | texto | customer_state | Região do cliente. | Mapeamento UF -> região (IBGE). | str |
| regiao_vendedor | texto | seller_state | Região do vendedor. | Mapeamento UF -> região (IBGE). | str |
| tipo_rota | texto | customer_state, seller_state | Mesma UF, mesma região ou entre regiões. | Comparação das UFs e das regiões; sem UF fica vazio. | object |
| faixa_peso | texto | product_weight_g | Faixa de peso real do produto. | Discretização em 6 faixas; peso zero ou vazio fica sem faixa. | object |
| frete_mediano_grupo | float | freight_value, tipo_rota, faixa_peso | Frete mediano dos itens com o mesmo tipo de rota e faixa de peso, em R$. | Mediana por grupo. | float64 |
| frete_relativo | float | freight_value, frete_mediano_grupo | Frete do item dividido pela mediana do grupo (1 = igual à mediana). | Razão; mediana zero fica vazio. | float64 |
| rota_mesma_uf | int | tipo_rota | 1 se o tipo de rota é 'mesma UF'. | One-hot com lista fixa. | int64 |
| rota_mesma_regiao | int | tipo_rota | 1 se o tipo de rota é 'mesma região'. | One-hot com lista fixa. | int64 |
| rota_entre_regioes | int | tipo_rota | 1 se o tipo de rota é 'entre regiões'. | One-hot com lista fixa. | int64 |
| cliente_norte | int | regiao_cliente | 1 se o cliente é da região Norte. | One-hot com lista fixa. | int64 |
| cliente_nordeste | int | regiao_cliente | 1 se o cliente é da região Nordeste. | One-hot com lista fixa. | int64 |
| cliente_centro_oeste | int | regiao_cliente | 1 se o cliente é da região Centro-Oeste. | One-hot com lista fixa. | int64 |
| cliente_sudeste | int | regiao_cliente | 1 se o cliente é da região Sudeste. | One-hot com lista fixa. | int64 |
| cliente_sul | int | regiao_cliente | 1 se o cliente é da região Sul. | One-hot com lista fixa. | int64 |
| vendedor_sudeste | int | regiao_vendedor | 1 se o vendedor é da região Sudeste. | One-hot com lista fixa. | int64 |
| vendedor_sul | int | regiao_vendedor | 1 se o vendedor é da região Sul. | One-hot com lista fixa. | int64 |
| faixa_peso_ord | float | faixa_peso | Faixa de peso em número (0 = até 300 g ... 5 = acima de 10 kg). | Codificação ordinal. | float64 |
| categoria_freq | float | product_category_name | Proporção de itens da base que são da mesma categoria. | Codificação por frequência; categoria vazia conta como um grupo. | float64 |
| price_log_z | float | price | price padronizada. | Z-score de log(1 + valor). | float64 |
| freight_value_log_z | float | freight_value | freight_value padronizada. | Z-score de log(1 + valor). | float64 |
| product_weight_g_log_z | float | product_weight_g | product_weight_g padronizada. | Z-score de log(1 + valor). | float64 |
| product_length_cm_minmax | float | product_length_cm | product_length_cm entre 0 e 1. | MinMax. | float64 |
| product_height_cm_minmax | float | product_height_cm | product_height_cm entre 0 e 1. | MinMax. | float64 |
| product_width_cm_minmax | float | product_width_cm | product_width_cm entre 0 e 1. | MinMax. | float64 |
| frete_pct_pedido_minmax | float | frete_pct_pedido | frete_pct_pedido entre 0 e 1. | MinMax. | float64 |
