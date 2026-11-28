# Dicionário de dados: colunas criadas pela frente 2

Modelo do Anexo C. São as 34 colunas que a frente 2 acrescenta à base da frente 1. A tabela final tem 60 colunas: estas 34 e mais 26 das 29 originais, que ficam com a descrição da frente 1. As outras 3 originais, com dados do anúncio, foram descartadas (diário, entrada 14). Gerado do notebook `frente2_transformacoes.ipynb`.

| Coluna | Tipo | Origem | Descrição | Tratamento aplicado |
|---|---|---|---|---|
| `volume_cm3` | float | product_length_cm, product_height_cm, product_width_cm | Volume da embalagem do produto em cm³. | Produto das três dimensões. |
| `peso_tarifavel_kg` | float | product_weight_g, peso_cubado_kg | Peso usado na cobrança do frete, em kg: o real, ou o cubado quando passa do limite e do peso real. | Cubado só acima de 10 kg; peso real vazio com cubado abaixo do limite fica vazio. |
| `qtd_itens_pedido` | int | order_id, order_item_id | Quantidade de itens do pedido. | Contagem por order_id. |
| `frete_pedido` | float | order_id, freight_value | Frete total do pedido, em R$. | Soma por order_id. |
| `valor_produtos_pedido` | float | order_id, price | Valor dos produtos do pedido, em R$. | Soma por order_id. |
| `valor_total_pedido` | float | frete_pedido, valor_produtos_pedido | Valor total pago no pedido, em R$. | Soma das duas colunas. |
| `linha_unica_pedido` | int | order_id | 1 em uma única linha de cada pedido; 0 nas demais. | Primeira ocorrência de cada order_id. |
| `frete_pct_pedido` | float | frete_pedido, valor_total_pedido | Parcela do valor total do pedido que é frete (0 a 1). | Razão; total zero fica vazio. |
| `frete_por_kg_tarifavel` | float | freight_value, peso_tarifavel_kg | Frete do item por kg tarifável, em R$/kg. | Razão; peso zero fica vazio. |
| `regiao_cliente` | texto | customer_state | Região do cliente. | Mapeamento UF -> região (IBGE). |
| `regiao_vendedor` | texto | seller_state | Região do vendedor. | Mapeamento UF -> região (IBGE). |
| `tipo_rota` | texto | customer_state, seller_state | Mesma UF, mesma região ou entre regiões. | Comparação das UFs e das regiões; sem UF fica vazio. |
| `faixa_peso` | texto | product_weight_g | Faixa de peso real do produto. | Discretização em 6 faixas; peso zero ou vazio fica sem faixa. |
| `frete_mediano_grupo` | float | freight_value, tipo_rota, faixa_peso | Frete mediano dos itens com o mesmo tipo de rota e faixa de peso, em R$. | Mediana por grupo. |
| `frete_relativo` | float | freight_value, frete_mediano_grupo | Frete do item dividido pela mediana do grupo (1 = igual à mediana). | Razão; mediana zero fica vazio. |
| `faixa_peso_ord` | float | faixa_peso | Faixa de peso em número (0 = até 300 g ... 5 = acima de 10 kg). | Codificação ordinal. |
| `categoria_freq` | float | product_category_name | Proporção de itens da base que são da mesma categoria. | Codificação por frequência; categoria vazia conta como um grupo. |
| `rota_mesma_uf` | int | tipo_rota | 1 se o tipo de rota é 'mesma UF'. | One-hot com lista fixa. |
| `rota_mesma_regiao` | int | tipo_rota | 1 se o tipo de rota é 'mesma região'. | One-hot com lista fixa. |
| `rota_entre_regioes` | int | tipo_rota | 1 se o tipo de rota é 'entre regiões'. | One-hot com lista fixa. |
| `cliente_norte` | int | regiao_cliente | 1 se o cliente é da região Norte. | One-hot com lista fixa. |
| `cliente_nordeste` | int | regiao_cliente | 1 se o cliente é da região Nordeste. | One-hot com lista fixa. |
| `cliente_centro_oeste` | int | regiao_cliente | 1 se o cliente é da região Centro-Oeste. | One-hot com lista fixa. |
| `cliente_sudeste` | int | regiao_cliente | 1 se o cliente é da região Sudeste. | One-hot com lista fixa. |
| `vendedor_sudeste` | int | regiao_vendedor | 1 se o vendedor é da região Sudeste. | One-hot com lista fixa. |
| `cliente_sul` | int | regiao_cliente | 1 se o cliente é da região Sul. | One-hot com lista fixa. |
| `vendedor_sul` | int | regiao_vendedor | 1 se o vendedor é da região Sul. | One-hot com lista fixa. |
| `price_log_z` | float | price | price padronizada. | Z-score de log(1 + valor). |
| `freight_value_log_z` | float | freight_value | freight_value padronizada. | Z-score de log(1 + valor). |
| `product_weight_g_log_z` | float | product_weight_g | product_weight_g padronizada. | Z-score de log(1 + valor). |
| `product_length_cm_minmax` | float | product_length_cm | product_length_cm entre 0 e 1. | MinMax. |
| `product_height_cm_minmax` | float | product_height_cm | product_height_cm entre 0 e 1. | MinMax. |
| `product_width_cm_minmax` | float | product_width_cm | product_width_cm entre 0 e 1. | MinMax. |
| `frete_pct_pedido_minmax` | float | frete_pct_pedido | frete_pct_pedido entre 0 e 1. | MinMax. |
