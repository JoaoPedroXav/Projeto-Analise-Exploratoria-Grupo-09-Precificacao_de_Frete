# Registro de uso de IA — Grupo 4

Modelo recebido da Frente 2 para o Anexo D. Os registros 1–5 foram transcritos
sem alterar os campos do integrante; continuam pendentes de revisão humana.
O registro da Frente 1 não está disponível no repositório: a equipe deve integrar
sua sequência, se necessário, e manter a correspondência das marcações no código.
As datas 25/11 e 27/11 foram mantidas como recebidas; confirmar ano com Emanuel.

| Nº | Data | Integrante | Ferramenta | Etapa e o que foi pedido | O que foi aproveitado | O que a equipe alterou ou verificou | Link da conversa |
|---|---|---|---|---|---|---|---|
| 1 | 25/11 | Emanuel Candido | Claude (Claude Code, Opus 5.5) | Análise: leitura do enunciado e diagnóstico da `base_tratada.csv` da frente 1 (nulos, datas inconsistentes, assimetrias, correlações, viabilidade dos atributos do briefing 4). | Contagens e diagnósticos usados para planejar a frente 2. Nenhum código desta etapa foi para o repositório. | (preencher) | (preencher, se a ferramenta gerar link) |
| 2 | 25/11 | Emanuel Candido | Claude (Claude Code, Opus 5.5) | Frente 2: geração do notebook `frentes/frente2/frente2_transformacoes.ipynb` (feature engineering, codificação, normalização, relatórios de seleção de atributos, função `transformar` e dicionário das colunas novas). | Código de todas as células marcadas com `# [IA] registro 2`. | (preencher) | (preencher, se a ferramenta gerar link) |
| 6 | 30/11 | Ícaro Ryan | OpenAI Codex | Código de integração e validações automatizadas em frentes/frente3/frente3_pipeline.ipynb, com os trechos desenvolvidos com apoio da IA marcados com # [IA] registro 6. Também aproveitei o dicionário de dados final e os registros de execução. | Executei o pipeline com os CSVs brutos do projeto. A execução gerou a base final com 110.197 itens e 60 colunas para uso no painel da Frente 4. |  | https://chatgpt.com/share/6b0db078-6f98-83e9-850b-7ed2321b75ff |
| 7 | 29/11 | Guilherme Mendes (Relátorio) | Gemini (4 Hydrogen) | Relátorio: Reformulação dos dicionarios de dados da Frente 3 para serem colocadas no relatório deste projeto, sem mecher nos valores colocados no dicionário original presente neste repositório. Também usei para verificar se não escrevi os valores de forma incorreta em relação ao projeto | Dicionário de Dados da Frente 3 | Verificação via Whatsapp do grupo | (preencher, se a ferramenta gerar link) |
| 8 | 27/11 | João Pedro | ChatGPT | Exploração dos dados: como contar pedidos por status e clientes e vendedores por estado. | Uso de `value_counts()` e `groupby()` com `nunique()` para contabilizar registros e entidades distintas. | Conferência das distribuições por status e estado prevista na exploração; resultados a confirmar no notebook. | https://chatgpt.com/share/6b0adc19-85d8-83e8-86a5-918c0c8a6985 |
| 9 | 27/11 | João Pedro | ChatGPT | Valores ausentes (orders): como verificar a relação entre datas nulas e o status dos pedidos. | Orientação para cruzar os indicadores de valores ausentes com o status dos pedidos. | Verificação da ausência de datas conforme a situação do pedido; resultados a confirmar no notebook. | https://chatgpt.com/share/6b0adc19-85d8-83e8-86a5-918c0c8a6985 |
| 10 | 27/11 | João Pedro | ChatGPT | Valores ausentes (products): como identificar produtos com peso e dimensões ausentes. | Orientação para identificar valores nulos nas colunas de peso, comprimento, altura e largura. | Foram mantidos os nulos das medidas físicas por não haver informação suficiente para recuperar os valores reais. | https://chatgpt.com/share/6b0adc19-85d8-83e8-86a5-918c0c8a6985 |
| 11 | 27/11 | João Pedro | ChatGPT | Outliers: como identificar valores extremos utilizando apenas o IQR e contar as ocorrências por coluna. | Cálculo de Q1, Q3 e IQR com `quantile()`, limites de 1,5 vezes o IQR e identificação dos registros fora dos limites. | Foi escolhido apenas o IQR, mantendo os registros extremos para a análise da precificação de frete. | https://chatgpt.com/share/6b0adc19-85d8-83e8-86a5-918c0c8a6985 |
| 12 | 27/11 | João Pedro | ChatGPT | Tratamento de valores inválidos: como transformar pesos iguais a zero em nulos e manter fretes iguais a zero. | Substituição condicional de pesos inválidos por valores nulos em Pandas, sem alterar os fretes zero. | Foi decidido anular os pesos zero e preservar os fretes zero, pois podem representar frete grátis. | https://chatgpt.com/share/6b0adc19-85d8-83e8-86a5-918c0c8a6985 |
| 13 | 27/11 | João Pedro | ChatGPT | Consistência temporal: avaliar se datas fora da ordem cronológica devem ser mantidas e separadas para conferência. | Comparação entre as datas das etapas dos pedidos e identificação dos registros cronologicamente inconsistentes. | Foi decidido preservar os registros e sinalizar as inconsistências, sem presumir qual data estava incorreta. | https://chatgpt.com/share/6b0adc19-85d8-83e8-86a5-918c0c8a6985 |
| 14 | 27/11 | João Pedro | ChatGPT | Padronização de cidades (sellers): como corrigir automaticamente grafias de cidades a partir dos CEPs e estados dos clientes. | Uso de `groupby()`, `nunique()`, `merge()` com `validate="many_to_one"` e `.loc` para corrigir divergências quando há uma única cidade de referência. | Foi escolhida a correção automática baseada em CEP e UF, sem lista manual; quantidade de correções a confirmar. | https://chatgpt.com/share/6b0adc19-85d8-83e8-86a5-918c0c8a6985 |
| 15 | 27/11 | João Pedro | ChatGPT | Tratamento de pedidos: avaliar a exclusão ou manutenção de pedidos cancelados, não entregues e sem itens. | Uso de `isin()` para identificar pedidos sem itens e orientação para comparar os recortes por status, considerando a disponibilidade de preço e frete. | Foi discutida a preservação dos status e a separação dos pedidos sem itens da análise de frete; aplicação final a confirmar. | https://chatgpt.com/share/6b0adc19-85d8-83e8-86a5-918c0c8a6985 |
| 16 | 27/11 | João Pedro | ChatGPT | Integração das cinco tabelas: como realizar os merges sem duplicar os itens nem alterar o valor total dos fretes. | Uso de `order_items` como base, `merge()` com `how="left"` e `validate="many_to_one"`, verificação das chaves e comparação de contagens e somas antes e depois das junções. | A junção foi planejada no nível de item; a contagem de registros, duplicatas e os totais de preço e frete devem ser conferidos no notebook. | https://chatgpt.com/share/6b0adc19-85d8-83e8-86a5-918c0c8a6985 |

O código existente da Frente 2 mantém `# [IA] registro 2`, associado ao registro 2.
Os novos trechos e as adaptações da Frente 1 são identificados pelo registro 6.
O notebook local da Frente 2 não foi sobrescrito: o pacote enviado adiciona uma
marcação de IA na primeira célula de código, mas não muda o comportamento.

As explicações técnicas do frentes/frente3/diario_frente3.md foram redigidas em primeira
pessoa com apoio de IA, por solicitação de Ícaro, e precisam de sua revisão final.
Sumário executivo, respostas de negócio e conclusões permanecem fora da
entrega da Frente 3. Os Anexos B/C/D originais não foram fornecidos; foi seguido o formato
das tabelas do pacote recebido. Links e campos humanos ainda precisam ser completados.

O pacote original em Downloads não foi alterado. Os arquivos
fictícios citados no registro 6 descrevem o histórico, não o conteúdo atual da entrega.
