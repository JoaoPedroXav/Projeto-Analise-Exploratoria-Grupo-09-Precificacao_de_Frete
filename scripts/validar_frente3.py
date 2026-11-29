# [IA] registro 6
"""Executa o notebook em kernel novo e verifica cenários críticos de integração.

Uso: python scripts/validar_frente3.py
Não precisa registrar um kernel global; usa o Python atual via kernelspec temporário.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import sys
import argparse
import contextlib
import io
import nbformat
from nbclient import NotebookClient

RAIZ = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--amostra-real', action='store_true',
                        help='Executa 200 pedidos reais; mantém o notebook principal intacto.')
    args = parser.parse_args()
    with TemporaryDirectory(prefix='kernel-frente3-') as temporaria:
        pasta = Path(temporaria) / 'kernels' / 'frente3-validacao'
        pasta.mkdir(parents=True)
        (pasta / 'kernel.json').write_text(json.dumps({
            'argv': [sys.executable, '-m', 'ipykernel_launcher', '-f', '{connection_file}'],
            'display_name': 'Frente 3 validação', 'language': 'python',
        }), encoding='utf-8')
        os.environ['JUPYTER_PATH'] = temporaria + os.pathsep + os.environ.get('JUPYTER_PATH','')
        os.environ['IPYTHONDIR'] = str(Path(temporaria) / 'ipython')
        os.environ['JUPYTER_RUNTIME_DIR'] = str(Path(temporaria) / 'runtime')
        caminho = RAIZ / 'frentes/frente3/frente3_pipeline.ipynb'
        nb = nbformat.read(caminho, as_version=4)
        if args.amostra_real:
            for cell in nb.cells:
                if cell.cell_type == 'code' and 'from pathlib import Path' in cell.source:
                    cell.source = cell.source.replace("NATUREZA_DADOS = 'base_completa'", "NATUREZA_DADOS = 'amostra_real'")
                    cell.source = cell.source.replace('N_PEDIDOS_AMOSTRA = None', 'N_PEDIDOS_AMOSTRA = 200')
                    cell.source = cell.source.replace("'base_analitica.csv'", "'base_analitica_AMOSTRA_REAL.csv'")
        nbformat.validate(nb)
        for cell in nb.cells:
            if cell.cell_type == 'code':
                assert cell.source.startswith('# [IA] registro 6')
                compile(cell.source, str(caminho), 'exec')
        NotebookClient(nb, timeout=180, kernel_name='frente3-validacao',
                       resources={'metadata': {'path': str(caminho.parent)}}).execute()
        if not args.amostra_real:
            nbformat.write(nb, caminho)
        print('PASSOU: notebook completo em kernel novo, incluindo exportação/releitura.')

    # Comparação com as células originais da Frente 1 na mesma entrada real.
    referencia = {'__name__':'__referencia__'}
    os.chdir(RAIZ)
    for cell in nb.cells:
        if cell.cell_type == 'code' and any(m in cell.source for m in
                                          ['from pathlib import Path', 'ARQUIVOS =', 'def preprocessar']):
            with contextlib.redirect_stdout(io.StringIO()):
                exec(cell.source, referencia)
    entrada_real = referencia['entrada']
    obtido = referencia['preprocessar'](**entrada_real)
    pd = referencia['pd']
    legado = {'pd':pd, 'np':referencia['np'], 'display':lambda *a, **kw: None,
              'datas':'order_purchase_timestamp order_approved_at order_delivered_carrier_date order_delivered_customer_date order_estimated_delivery_date'.split(),
              'medidas':'product_weight_g product_length_cm product_height_cm product_width_cm'.split(),
              **{'df_'+nome:df.copy() for nome,df in entrada_real.items()}}
    original = nbformat.read(RAIZ / 'frentes/frente1/exploracao_e_limpeza.ipynb', as_version=4)
    with contextlib.redirect_stdout(io.StringIO()):
        for indice in [20,21,22,23,24,25,26,28,33]:
            exec(original.cells[indice].source, legado)
    esperado = referencia['transformar'](legado['df_analise'])
    # A comparação por coluna ignora a ordem física no arquivo e o dtype de leitura
    # de identificadores; compara todos os valores das 60 colunas, sem tolerância.
    esperado = esperado[obtido.columns]
    pd.testing.assert_frame_equal(obtido, esperado, check_dtype=False, check_exact=True)
    assert len(obtido.columns) == 60
    print('PASSOU: 60 colunas com valores idênticos às células originais da Frente 1 + transformar.')
    if not args.amostra_real:
        assert len(obtido) == 110197 and obtido['order_id'].nunique() == 96478
        assert obtido.attrs['auditoria']['cidades_vendedores_corrigidas'] == 72
        assert obtido.attrs['auditoria']['pedidos_datas_inconsistentes'] == 1382
        assert obtido.attrs['auditoria']['pedidos_sem_itens'] == 775
        assert round(float(obtido['freight_value'].sum()),2) == 2198275.64
        print('PASSOU: contagens e frete reproduzem os diários das Frentes 1 e 2 na base completa.')

    # Exercita integridade e imutabilidade em recorte REAL, sem arquivos fictícios.
    namespace = referencia
    preprocessar = referencia['preprocessar']
    recortar = referencia['recortar_por_pedido']
    brutos = recortar(referencia['brutos'], 200, 42)
    copia = {n:d.copy(deep=True) for n,d in brutos.items()}
    saida = preprocessar(**brutos)
    for nome in brutos:
        pd.testing.assert_frame_equal(copia[nome], brutos[nome])
    assert len(saida) == 224 and saida['order_id'].nunique() == 195
    assert list(saida.columns) == list(obtido.columns)
    ids = saida['order_id'].drop_duplicates().iloc[:4]
    for pedido in ids:
        um = {n:d.copy() for n,d in brutos.items()}
        um['orders'] = um['orders'].loc[um['orders']['order_id'].eq(pedido)]
        amostra = recortar(um, 1)
        resultado = preprocessar(**amostra)
        assert list(resultado.columns) == list(saida.columns)
        assert resultado['order_id'].nunique() == 1
        assert len(resultado) == len(amostra['items'])
        assert resultado['linha_unica_pedido'].sum() == 1
    print('PASSOU: entradas reais preservadas e 4 recortes reais de um pedido com 60 colunas.')

    def precisa_falhar(tabelas, mensagem):
        try:
            preprocessar(**tabelas)
        except ValueError as erro:
            assert mensagem in str(erro), str(erro)
        else:
            raise AssertionError('Era esperado um erro: '+mensagem)

    conflitantes = {n:d.copy() for n,d in brutos.items()}
    linha = conflitantes['products'].iloc[[0]].copy()
    linha['product_weight_g'] = 999
    conflitantes['products'] = pd.concat([conflitantes['products'], linha], ignore_index=True)
    precisa_falhar(conflitantes, 'chave nula ou duplicada')
    orfaos = {n:d.copy() for n,d in brutos.items()}
    produto_referenciado = saida['product_id'].iloc[0]
    orfaos['products'] = orfaos['products'].loc[~orfaos['products']['product_id'].eq(produto_referenciado)]
    precisa_falhar(orfaos, 'referências órfãs')
    sem_coluna = {n:d.copy() for n,d in brutos.items()}
    sem_coluna['customers'] = sem_coluna['customers'].drop(columns='customer_state')
    precisa_falhar(sem_coluna, 'colunas ausentes')
    sem_entregues = {n:d.copy() for n,d in brutos.items()}
    sem_entregues['orders']['order_status'] = 'canceled'
    precisa_falhar(sem_entregues, 'Nenhum item de pedido entregue')
    print('PASSOU: erros claros para chave conflitante, referência órfã, coluna ausente e recorte vazio.')


if __name__ == '__main__':
    main()
