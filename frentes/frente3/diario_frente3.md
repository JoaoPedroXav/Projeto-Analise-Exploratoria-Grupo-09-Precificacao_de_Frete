# Diário de decisões: entradas da frente 3

Ciência de Dados — Grupo 4 · Ícaro · Briefing 4: Precificação de Frete.

Neste diário, descrevo as escolhas que fiz para integrar as etapas anteriores,
executar o pipeline a partir dos CSVs brutos, validar o resultado e preparar
o arquivo para a Frente 4. A implementação, os testes automatizados e a
redação técnica tiveram apoio de IA, conforme o registro 6 de
[`uso_de_ia.md`](../../uso_de_ia.md), na raiz do projeto.

Mantive o formato utilizado pelas outras frentes. As contagens abaixo vêm da
execução com a base real em 29/11/2026. As regras de limpeza e transformação
reaproveitadas continuam referenciadas nos diários das Frentes 1 e 2.

| Nº | Etapa | Problema encontrado | Decisão tomada | Justificativa | Impacto nos dados |
|---|---|---|---|---|---|
| 1 | Configuração e leitura | Os notebooks anteriores usam caminhos próprios, e eu precisava executar minha entrega no VS Code e em outras máquinas. | Deixei a pasta dos brutos e o caminho da saída configuráveis no início. Separei a leitura dos cinco CSVs da função de processamento. | Escolhi essa organização para indicar a pasta dos dados e executar tudo sem alterar o tratamento nem depender de caminhos de outra pessoa. | Cinco entradas: orders, items, products, customers e sellers. Na base real: 99.441 pedidos, 112.650 itens, 32.951 produtos, 99.441 clientes e 3.095 vendedores. |
| 2 | Integração da limpeza | A Frente 1 reúne limpeza, exploração e gráficos no mesmo notebook. | Integrei os tratamentos existentes à função `preprocessar(orders, items, products, customers, sellers)`, trabalhando com cópias. Deixei gráficos e exploração fora do pipeline. | Reaproveitei a limpeza para manter compatibilidade com a etapa anterior. As cópias preservam os brutos e permitem repetir a execução sem acumular alterações. | Entradas preservadas; 0 duplicatas completas removidas na base real. A regra herdada corrigiu 72 cidades de vendedores e preservou 1.382 pedidos com cronologia inconsistente, contabilizados na auditoria. |
| 3 | Junções e granularidade | Os cruzamentos poderiam multiplicar itens e repetir valores de frete. | Mantive items como tabela principal e uni orders por `order_id`, products por `product_id`, customers por `customer_id` e sellers por `seller_id`, com junções à esquerda e `validate='many_to_one'`. Incluí a conferência da chave composta `(order_id, order_item_id)`. | Cada linha precisa continuar representando um item. A validação das relações permite detectar multiplicação antes da exportação. | 112.650 itens antes e depois de cada junção; 0 chaves compostas duplicadas e 0 referências órfãs. Frete total preservado em R$ 2.251.909,54 antes do filtro de status. |
| 4 | Proteções de integridade | Uma nova entrada poderia conter chave nula/conflitante, referência órfã ou estrutura incompatível. | Adotei verificações que interrompem a execução com mensagem clara nesses casos, sem escolher registros ou excluir dados automaticamente. Também interrompi o fluxo quando não há itens entregues. | Sem uma regra de correção definida, continuar poderia esconder associações incorretas ou entregar uma base incompleta ao painel. | Essas falhas não ocorreram na base real. Testes controlados sobre cópias dos dados reais confirmaram as mensagens de erro. Não houve exclusão adicional por essas proteções. |
| 5 | Integração com a Frente 2 | `transformar` espera uma base limpa por item. A Frente 2 utilizou pedidos entregues, conforme a entrada 16 de seu diário. | Mantive o filtro `order_status == 'delivered'` após as junções e chamei `frente2.transformar`, preservando suas regras e parâmetros. Ajustei a representação das UFs ausentes na ponte de tipos para compatibilidade. | Escolhi reutilizar o módulo recebido para evitar versões diferentes das transformações e reproduzir a base da Frente 2. | 2.453 itens de outros status fora da tabela analítica; saída com 110.197 itens de 96.478 pedidos entregues e R$ 2.198.275,64 de frete. A comparação automatizada encontrou valores idênticos nas 60 colunas em relação à Frente 1 original seguida de `transformar`. |
| 6 | Amostra reproduzível | Selecionar itens isolados poderia cortar parte de um pedido e gerar totais parciais. | Configurei a seleção por `order_id`, com semente 42, mantendo todos os itens e as referências correspondentes nas outras tabelas. | Assim consigo demonstrar o pipeline com uma amostra menor, preservando a composição dos pedidos e repetindo a seleção com a mesma entrada. | Recorte de 200 pedidos brutos: 228 itens, 198 produtos, 200 clientes e 149 vendedores. Após o filtro: 224 itens de 195 pedidos entregues e as mesmas 60 colunas. |
| 7 | Validação e reprodutibilidade | Terminar sem erro não comprova conservação de itens, somas e unidades. | Incluí validações automatizadas de chaves, contagens, somas, tipos, nulos, fórmulas e infinitos. Solicitei a execução em kernel novo na amostra real e na base completa, além da comparação com o código original. | Essas verificações detectam erros de integração e conferem se o notebook funciona com Executar Tudo, sem depender de execuções anteriores. | As duas execuções passaram nas validações, com 0 infinitos. Permaneceram 26 itens sem peso e 18 sem dimensões, conforme as regras herdadas; não acrescentei imputação de medidas. |
| 8 | Exportação para a Frente 4 | O painel precisa receber um CSV documentado, menor que 100 MB, com granularidade e unidades claras. | Configurei a exportação após as validações, em UTF-8, com vírgula, ponto decimal e sem índice. Mantive o arredondamento da Frente 2 e acrescentei a conferência de tamanho e a releitura. Documentei como contar pedidos sem repetir seus totais. | Essa configuração mantém a leitura compatível com pandas e orienta a Frente 4 sobre o uso correto dos valores por item e por pedido. | `dados/frente_3/base_analitica.csv`: 110.197 linhas, 60 colunas e 61.413.873 bytes (61,41 MB). A releitura confirmou a estrutura e a preservação dos prefixos de CEP. A integração com Streamlit ainda precisa ser validada. |
| 9 | Dicionário da tabela final | O dicionário da Frente 2 descreve as derivadas, mas o CSV também contém colunas originais que precisam ser explicadas. | Reaproveitei as descrições das 34 derivadas e acrescentei as 26 originais. Registrei tipo, origem, descrição, unidade e tratamento, mantendo as colunas utilizadas nos cálculos. | Organizei o dicionário completo para que a Frente 4 interprete os dados sem precisar reconstruir as etapas dos notebooks anteriores. | As 60 colunas estão documentadas em `frentes/frente3/dicionario_frente3.md` e no dicionário CSV exportado. O notebook lê o dicionário Markdown, confere a cobertura das colunas e gera um manifesto com configuração, versões, hashes e auditoria. |

## Pendências da minha entrega

Ainda preciso revisar a redação final e explicar o código da minha parte,
conferir o formato com os anexos originais e validar a integração do CSV com
o painel da Frente 4. As validações são executadas na seção 5 do
[notebook](frente3_pipeline.ipynb); os pontos de compatibilidade estão abaixo.

Mantive os diários das outras frentes preservados. Este documento trata da
minha responsabilidade de pipeline e reprodutibilidade; as análises e
conclusões de negócio continuam nas frentes responsáveis.

## Conferências de integração

- Encontrei uma divergência na Frente 1: a entrada 11 do diário prevê `Int64`
  para nome, descrição e fotos do cadastro, mas a célula 22 só faz conversão
  numérica. Preservei o código; essas três colunas são descartadas pela Frente 2.
- Mantive o comportamento da Frente 2 que admite peso cubado acima de 10 kg
  quando o peso real está ausente. Na base recebida, os 26 itens sem peso real
  também ficaram sem peso tarifável. A aplicação histórica do divisor 6000 e
  do limiar de 10 kg ainda precisa ser confirmada.
- Mantive a correção de cidades da Frente 1: ela depende da referência por
  CEP/UF e corrigiu 72 vendedores na base completa e 0 na amostra. Medianas,
  frequências e escalas da Frente 2 também são calculadas sobre a base recebida.
- Preservei o `groupby.sum()` da Frente 2, que pode somar zero em grupos
  totalmente ausentes. Isso não ocorreu com preço ou frete na base real.
- Para o painel, documentei no dicionário que totais se repetem por item.
  Após filtros por produto ou vendedor, pedidos devem ser contados com
  `order_id.nunique()`; `linha_unica_pedido` deve ser usada antes desses filtros.
