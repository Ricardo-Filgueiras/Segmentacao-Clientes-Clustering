"""Leitura e validação dos dados de entrada, usada por todos os notebooks."""
from pathlib import Path

import pandas as pd

import config

PASTA = Path(config.PASTA_DADOS)

OBRIGATORIAS = {
    'clientes': ['cliente_id', 'cidade', 'estado', 'latitude', 'longitude'],
    'vendas': ['cliente_id', 'data_venda', 'qtd_vendida', 'preco_praticado'],
}


def _ler_entrada(nome):
    caminho = PASTA / f'df_{nome}.csv'
    if not caminho.exists():
        return None
    ids = ('cliente_id', 'produto_id', 'pedido_id')
    renomear = config.RENOMEAR.get(nome, {})
    # IDs são lidos como texto para não perder zeros à esquerda
    tipos = {col: str for col in (*ids, *(k for k, v in renomear.items() if v in ids))}
    df = pd.read_csv(caminho, sep=config.SEPARADOR, decimal=config.DECIMAL, encoding=config.ENCODING, dtype=tipos)
    df = df.rename(columns=renomear)
    for col in ids:
        if col in df:
            df[col] = df[col].astype('string').str.strip().astype(object)
    return df


def _numeros(df, colunas, tabela, erros):
    for col in colunas:
        valores = pd.to_numeric(df[col], errors='coerce')
        ruins = valores.isna() & df[col].notna()
        if ruins.any():
            erros.append(f'{tabela}.{col}: {ruins.sum()} valor(es) não numérico(s), ex.: '
                         f'{df.loc[ruins, col].iloc[0]!r}. Confira DECIMAL em config.py')
        df[col] = valores


def _datas(df, col, tabela, erros):
    valores = pd.to_datetime(df[col], format=config.FORMATO_DATA or 'ISO8601', errors='coerce')
    ruins = valores.isna() & df[col].notna()
    if ruins.any():
        erros.append(f'{tabela}.{col}: {ruins.sum()} data(s) inválida(s), ex.: '
                     f'{df.loc[ruins, col].iloc[0]!r}. Confira FORMATO_DATA em config.py')
    df[col] = valores


def _parar_se(erros):
    if erros:
        raise ValueError('Problemas nos dados de entrada:\n- ' + '\n- '.join(erros))


def carregar_dados(avisar=True):
    """Lê e valida as tabelas. Retorna (clientes, vendas, produtos)."""
    erros, avisos = [], []
    clientes, vendas, produtos = (_ler_entrada(n) for n in ('clientes', 'vendas', 'produtos'))

    for nome, df in (('clientes', clientes), ('vendas', vendas)):
        if df is None:
            erros.append(f'arquivo não encontrado: {PASTA / f"df_{nome}.csv"}')
            continue
        faltam = [c for c in OBRIGATORIAS[nome] if c not in df]
        if faltam:
            erros.append(f'{nome}: faltam as colunas {faltam}. Colunas do arquivo: {list(df.columns)}')
    _parar_se(erros)

    # Clientes
    for col in ('cidade', 'estado'):
        clientes[col] = clientes[col].astype('string').str.strip().astype(object)
    for col in ('cliente_id', 'cidade', 'estado'):
        vazios = clientes[col].isna() | (clientes[col] == '')
        if vazios.any():
            erros.append(f'clientes.{col}: {vazios.sum()} valor(es) vazio(s)')
    repetidos = clientes['cliente_id'].duplicated().sum()
    if repetidos:
        erros.append(f'clientes.cliente_id: {repetidos} repetido(s); é preciso uma linha por cliente')

    _numeros(clientes, ['latitude', 'longitude'], 'clientes', erros)
    fora = ~(clientes['latitude'].between(-90, 90) & clientes['longitude'].between(-180, 180))
    fora &= clientes[['latitude', 'longitude']].notna().all(axis=1)
    if fora.any():
        erros.append(f'clientes: {fora.sum()} coordenada(s) fora do intervalo válido')
    sem_coord = clientes[['latitude', 'longitude']].isna().any(axis=1)
    if sem_coord.any():
        for col in ('latitude', 'longitude'):
            media = clientes.groupby(['cidade', 'estado'])[col].transform('mean')
            clientes[col] = clientes[col].fillna(media)
        restam = clientes[['latitude', 'longitude']].isna().any(axis=1).sum()
        if restam:
            erros.append(f'clientes: {restam} sem coordenadas, em cidades onde ninguém tem coordenada')
        avisos.append(f'{sem_coord.sum()} cliente(s) sem coordenadas: usada a média da cidade')

    # Colunas opcionais de clientes
    for col in ('nome', 'cep'):
        clientes[col] = clientes[col].fillna('') if col in clientes else ''
    for col in ('data_nascimento', 'data_cadastro'):
        if col in clientes:
            _datas(clientes, col, 'clientes', erros)
        else:
            clientes[col] = pd.NaT
            avisos.append(f'clientes sem {col}: os indicadores que dependem dela ficam vazios')

    # Vendas
    _numeros(vendas, ['qtd_vendida', 'preco_praticado'], 'vendas', erros)
    _datas(vendas, 'data_venda', 'vendas', erros)
    for col in OBRIGATORIAS['vendas']:
        vazios = vendas[col].isna().sum()
        if vazios and not any(f'vendas.{col}:' in e for e in erros):
            erros.append(f'vendas.{col}: {vazios} valor(es) vazio(s)')
    orfas = ~vendas['cliente_id'].isin(clientes['cliente_id'])
    if orfas.all():
        erros.append('nenhuma venda tem cliente_id presente em clientes')
    elif orfas.any():
        avisos.append(f'{orfas.sum()} venda(s) de clientes fora do cadastro foram ignoradas')
    _parar_se(erros)
    vendas = vendas[~orfas].reset_index(drop=True)

    negativas = (vendas['qtd_vendida'] <= 0) | (vendas['preco_praticado'] < 0)
    if negativas.any():
        avisos.append(f'{negativas.sum()} venda(s) com quantidade ou preço não positivo (devoluções?) entraram no cálculo')
    if 'pedido_id' not in vendas:
        vendas['pedido_id'] = vendas.index.astype(str)
        avisos.append('vendas sem pedido_id: cada linha conta como uma compra')
    if 'produto_id' not in vendas:
        vendas['produto_id'] = 'sem_produto'

    # Produtos (opcional): garante uma linha para cada produto vendido
    if produtos is None or 'produto_id' not in produtos:
        produtos = pd.DataFrame({'produto_id': pd.Series(dtype=object)})
        avisos.append('sem tabela de produtos: categoria e desconto ficam neutros')
    if produtos['produto_id'].duplicated().any():
        raise ValueError('Problemas nos dados de entrada:\n- produtos.produto_id tem valores repetidos')
    novos = sorted(set(vendas['produto_id'].dropna()) - set(produtos['produto_id']))
    produtos = produtos.merge(pd.DataFrame({'produto_id': novos}, dtype=object), on='produto_id', how='outer')
    for col, padrao in (('nome', ''), ('categoria', 'Sem categoria')):
        produtos[col] = produtos[col].fillna(padrao) if col in produtos else padrao
    if 'preco_base' not in produtos:
        produtos['preco_base'] = float('nan')
    _numeros(produtos, ['preco_base'], 'produtos', erros)
    _parar_se(erros)

    ultima = vendas['data_venda'].max()
    ref = data_referencia(vendas)
    if ref < ultima:
        raise ValueError(f'DATA_REFERENCIA ({ref:%Y-%m-%d}) é anterior à última venda ({ultima:%Y-%m-%d}). Ajuste em config.py')
    if (ref - ultima).days > 60:
        avisos.append(f'DATA_REFERENCIA está {(ref - ultima).days} dias depois da última venda: confira em config.py')

    if avisar:
        print(f'Dados carregados de {PASTA}: {len(clientes)} clientes, {len(vendas)} vendas, {len(produtos)} produtos')
        print(f'Data de referência: {ref:%Y-%m-%d}')
        for a in avisos:
            print(f'⚠️ {a}')
    return clientes, vendas, produtos


def data_referencia(vendas=None):
    """Data usada como "hoje" nos cálculos."""
    if config.DATA_REFERENCIA:
        return pd.Timestamp(config.DATA_REFERENCIA)
    if vendas is None:
        vendas = carregar_dados(avisar=False)[1]
    return vendas['data_venda'].max().normalize() + pd.Timedelta(days=1)


def ler_resultado(nome):
    """Lê um arquivo gerado por outro notebook."""
    caminho = PASTA / nome
    if not caminho.exists():
        raise FileNotFoundError(f'{caminho} não existe. Rode antes os notebooks anteriores.')
    return pd.read_csv(caminho, dtype={'cliente_id': str})
