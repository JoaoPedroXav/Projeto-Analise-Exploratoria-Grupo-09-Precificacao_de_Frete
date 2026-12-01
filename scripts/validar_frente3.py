# [IA] registro 6
"""Executa o notebook da Frente 3 em kernel novo e valida a base oficial."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import os
import sys

import nbformat
import pandas as pd
from nbclient import NotebookClient

RAIZ = Path(__file__).resolve().parents[1]
CAMINHO_NOTEBOOK = RAIZ / 'notebooks' / '03_pipeline.ipynb'
CAMINHO_BASE = RAIZ / 'dados' / 'base_analitica.csv'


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
    assert 'entrada: dados/brutos' in saidas
    assert f'Saída: {CAMINHO_BASE.relative_to(RAIZ)}' in saidas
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

    nbformat.write(notebook, CAMINHO_NOTEBOOK)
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
