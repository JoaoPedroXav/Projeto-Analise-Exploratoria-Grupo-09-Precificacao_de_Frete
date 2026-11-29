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
| 3 | 25/11 | Emanuel Candido | Claude (Claude Code, Opus 5.5) | Diário de decisões: redação das entradas da frente 2 (problema, decisão, justificativa e impacto), com números medidos no notebook e pesquisa da fonte do divisor de cubagem. Feito depois de a professora liberar a IA nessa parte. | Texto do `frentes/frente2/diario_frente2.md`. As entradas marcadas "a confirmar" são propostas. | (preencher: o que o grupo aprovou ou mudou) | (preencher, se a ferramenta gerar link) |
| 4 | 27/11 | Emanuel Candido | Claude (Claude Code, Opus 5.5) | Frente 2 sobre a base nova: rodar o notebook da limpeza com os CSVs oficiais, aplicar no notebook as decisões aprovadas (limite de 10 kg no peso cubado, mediana por estado, 7 colunas descartadas), gerar `dados/frente_2/base_frente2.csv` e atualizar o diário com os números novos. | Código alterado nas células marcadas com `# [IA] registro 2`, o CSV gerado e o texto atualizado do `frentes/frente2/diario_frente2.md`. | (preencher) | (preencher, se a ferramenta gerar link) |
| 5 | 27/11 | Emanuel Candido | Claude (Claude Code, Opus 5.5) | Entrega para a frente 3: gerar o módulo `frentes/frente2/frente2.py` a partir do notebook, o `frentes/frente2/dicionario_frente2.md`, o `requirements_frente2.txt`, o `LEIA-ME_frente2.md` e o pacote `frente2_para_frente3.zip`, com testes do módulo contra o notebook. | Módulo (mesmo código das funções do notebook), dicionário, guia de uso e pacote. | (preencher) | (preencher, se a ferramenta gerar link) |
| 6 | 29/11/2026 | Ícaro (Frente 3) | OpenAI Codex | Defini que minha entrega seria um notebook executável do início ao fim no VS Code, reaproveitando a limpeza da Frente 1 e a função transformar da Frente 2. Solicitei apoio da IA para implementar preprocessar, organizar a leitura e a exportação dos CSVs, criar validações e documentar o pipeline, incluindo apoio à redação das minhas decisões no diário da Frente 3. Forneci os arquivos das outras frentes e as bases brutas utilizadas pelo grupo. | Aproveitei o código de integração no frentes/frente3/frente3_pipeline.ipynb, marcado com # [IA] registro 6, as validações automatizadas, o dicionário final e os registros técnicos de execução. O pipeline gerou o CSV real com 110.197 itens e 60 colunas para a Frente 4. | Orientei o reaproveitamento das regras existentes, a preservação dos arquivos das outras frentes e a limitação da entrega à competência da Frente 3. Solicitei a organização dos arquivos e a adequação dos documentos ao padrão do grupo. As verificações automatizadas executadas com apoio da IA compararam a saída com as Frentes 1 e 2 e conferiram contagens, chaves e tamanho do CSV. Ainda preciso revisar e explicar o código com a equipe, revisar as explicações e justificativas do meu diário, conferir os anexos e validar a integração com o painel. | Link ainda não incluído; posso acrescentar o link compartilhável ou apresentar o histórico desta conversa. |

O código existente da Frente 2 mantém `# [IA] registro 2`, associado ao registro 2.
Os novos trechos e as adaptações da Frente 1 são identificados pelo registro 6.
O notebook local da Frente 2 não foi sobrescrito: o pacote enviado adiciona uma
marcação de IA na primeira célula de código, mas não muda o comportamento.

As explicações técnicas do frentes/frente3/diario_frente3.md foram redigidas em primeira
pessoa com apoio de IA, por solicitação de Ícaro, e precisam de sua revisão final.
Sumário executivo, respostas de negócio e conclusões permanecem fora da
entrega da Frente 3. Os Anexos B/C/D originais não foram fornecidos; foi seguido o formato
das tabelas do pacote recebido. Links e campos humanos ainda precisam ser completados.

Os guias e as dependências do pacote da Frente 2
foram consolidados. O pacote original em Downloads não foi alterado. Os arquivos
fictícios citados no registro 6 descrevem o histórico, não o conteúdo atual da entrega.
