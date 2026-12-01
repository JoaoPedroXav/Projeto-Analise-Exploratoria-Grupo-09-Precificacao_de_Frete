# [IA] registro 6
"""Executa o notebook da Frente 3 em kernel novo e valida a base oficial."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import sys
import contextlib
import io

import nbformat
import pandas as pd
from nbclient import NotebookClient

RAIZ = Path(__file__).resolve().parents[1]
CAMINHO_NOTEBOOK = RAIZ / 'notebooks' / '03_pipeline.ipynb'
CAMINHO_BASE = RAIZ / 'dados' / 'base_analitica.csv'


# [IA] registro 18: regressão de cidades em recortes pequenos e na base completa.
def validar_amostras(notebook):
    namespace = {'__name__': '__validacao_amostras__'}
    fonte_preprocessar = None
    with contextlib.redirect_stdout(io.StringIO()):
        for cell in notebook.cells:
            if cell.cell_type == 'code' and any(m in cell.source for m in
                    ['from pathlib import Path', 'ARQUIVOS =', 'def preprocessar']):
                exec(cell.source, namespace)
                if 'def preprocessar' in cell.source:
                    fonte_preprocessar = cell.source
    brutos = namespace['brutos']
    preprocessar = namespace['preprocessar']
    completo = preprocessar(**brutos)
    # Comparar com a atribuição anterior na base completa, onde havia correções.
    legado = dict(namespace)
    exec(fonte_preprocessar.replace(
        ".map(novas_cidades).astype('string').fillna(df_sellers_limpo['seller_city'])",
        ".map(novas_cidades).fillna(df_sellers_limpo['seller_city']).astype('string')",
    ), legado)
    pd.testing.assert_frame_equal(completo, legado['preprocessar'](**brutos), check_exact=True)
    assert completo.shape == (110197, 60)
    assert completo.attrs['auditoria']['cidades_vendedores_corrigidas'] == 72
    print('PASSOU: 60 colunas idênticas ao código anterior na base completa.')
    sem_correcoes = 0
    for semente in [42, 7, 21, 99]:
        tabelas = dict(brutos)
        if semente != 42:
            tabelas['orders'] = brutos['orders'].loc[
                brutos['orders']['order_status'].eq('delivered')
                & brutos['orders']['order_id'].isin(brutos['items']['order_id'])]
        for quantidade in [1, 50, 200, 1000]:
            recorte = namespace['recortar_por_pedido'](tabelas, quantidade, semente)
            originais = {nome: df.copy(deep=True) for nome, df in recorte.items()}
            resultado = preprocessar(**recorte)
            entregues = recorte['orders'].loc[recorte['orders']['order_status'].eq('delivered'), 'order_id']
            itens = recorte['items'].loc[recorte['items']['order_id'].isin(entregues)]
            pd.testing.assert_frame_equal(
                resultado[['order_id', 'order_item_id']].reset_index(drop=True),
                itens[['order_id', 'order_item_id']].reset_index(drop=True), check_dtype=False)
            assert list(resultado.columns) == list(completo.columns)
            assert isinstance(resultado['seller_city'].dtype, pd.StringDtype)
            for nome in recorte:
                pd.testing.assert_frame_equal(recorte[nome], originais[nome])
            if resultado.attrs['auditoria']['cidades_vendedores_corrigidas'] == 0:
                sem_correcoes += 1
                cidades = recorte['sellers'].set_index('seller_id')['seller_city'].astype('string').str.strip().str.lower().replace('', pd.NA)
                pd.testing.assert_series_equal(
                    resultado['seller_city'], resultado['seller_id'].map(cidades), check_names=False)
            if quantidade == 1:
                assert resultado.attrs['auditoria']['cidades_vendedores_corrigidas'] == 0
            print(f'PASSOU: {quantidade} pedidos; semente {semente}; cidades e entradas preservadas.')
    assert sem_correcoes >= 12
    print(f'PASSOU: {sem_correcoes} recortes sem cidades para corrigir.')


def main():
    with TemporaryDirectory(prefix='kernel-frente3-') as temporaria:
        pasta_kernel = Path(temporaria) / 'kernels' / 'frente3-validacao'
        pasta_kernel.mkdir(parents=True)
        (pasta_kernel / 'kernel.json').write_text(json.dumps({
            'argv': [sys.executable, '-m', 'ipykernel_launcher', '-f', '{connection_file}'],
            'display_name': 'Frente 3 validação', 'language': 'python',
        }), encoding='utf-8')
        os.environ['JUPYTER_PATH'] = (
            temporaria + os.pathsep + os.environ.get('JUPYTER_PATH', '')
        )
        os.environ['IPYTHONDIR'] = str(Path(temporaria) / 'ipython')
        os.environ['JUPYTER_RUNTIME_DIR'] = str(Path(temporaria) / 'runtime')

        notebook = nbformat.read(CAMINHO_NOTEBOOK, as_version=4)
        nbformat.validate(notebook)
        for cell in notebook.cells:
            if cell.cell_type == 'code':
                assert cell.source.startswith('# [IA] registro 6')
                compile(cell.source, str(CAMINHO_NOTEBOOK), 'exec')

        NotebookClient(
            notebook,
            timeout=180,
            kernel_name='frente3-validacao',
            resources={'metadata': {'path': str(CAMINHO_NOTEBOOK.parent)}},
        ).execute()

    saidas = '\n'.join(
        ''.join(output.get('text', []))
        for cell in notebook.cells
        if cell.cell_type == 'code'
        for output in cell.get('outputs', [])
    )
    saidas_normalizadas = saidas.replace('\\', '/')
    assert 'entrada: dados/brutos' in saidas_normalizadas
    assert f'Saída: {CAMINHO_BASE.relative_to(RAIZ).as_posix()}' in saidas_normalizadas
    assert str(RAIZ) not in saidas
    assert 'Exportado: base_analitica.csv' in saidas
    assert CAMINHO_BASE.is_file(), f'Base oficial não gerada: {CAMINHO_BASE}'

    dados = pd.read_csv(
        CAMINHO_BASE,
        dtype={
            coluna: 'string'
            for coluna in pd.read_csv(CAMINHO_BASE, nrows=0).columns
            if (coluna.endswith('_id') and coluna != 'order_item_id')
            or 'zip_code_prefix' in coluna
        },
    )
    assert dados.shape == (110197, 60), dados.shape
    assert dados['order_id'].nunique() == 96478
    assert dados[['order_id', 'order_item_id']].notna().all().all()
    assert not dados.duplicated(['order_id', 'order_item_id']).any()
    assert dados['order_status'].eq('delivered').all()
    assert round(float(dados['freight_value'].sum()), 2) == 2198275.64
    assert CAMINHO_BASE.stat().st_size < 100_000_000
    assert not (RAIZ / 'dados' / 'frente_3' / 'base_analitica.csv').exists()
    assert not CAMINHO_BASE.with_suffix('.dicionario.csv').exists()
    assert not CAMINHO_BASE.with_suffix('.manifesto.json').exists()

    validar_amostras(notebook)
    print('PASSOU: notebook completo executado em kernel novo.')
    print(
        f'PASSOU: {CAMINHO_BASE.relative_to(RAIZ)} — '
        f'{len(dados)} linhas, {len(dados.columns)} colunas, '
        f'{dados["order_id"].nunique()} pedidos, sem chaves de item duplicadas; '
        f'frete total R$ {dados["freight_value"].sum():,.2f}.'
    )
    print('PASSOU: somente a base analítica oficial foi exportada.')


if __name__ == '__main__':
    main()
