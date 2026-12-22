"""Configurações do projeto. Para usar um novo dataset, altere apenas este arquivo.

Depois de alterar, reinicie o kernel e rode os notebooks na ordem: 01, 02, 03, 05, 06, 07, 08.
"""

# ── Arquivos ────────────────────────────────────────────────────────────────
# Pasta com df_clientes.csv e df_vendas.csv (obrigatórios) e df_produtos.csv (opcional).
# Os resultados são gravados na mesma pasta. '../data/mydata' fica fora do Git.
PASTA_DADOS = '../data'

# Formato dos CSVs de entrada (Excel em português costuma usar ';' e ',')
SEPARADOR = ','
DECIMAL = '.'
ENCODING = 'utf-8'
FORMATO_DATA = None   # ex.: '%d/%m/%Y'; None = AAAA-MM-DD

# Nomes de colunas diferentes no novo dataset: {'nome_no_arquivo': 'nome_no_projeto'}
RENOMEAR = {
    'clientes': {},   # ex.: {'id_cliente': 'cliente_id', 'uf': 'estado'}
    'vendas': {},
    'produtos': {},
}

# ── Análise ─────────────────────────────────────────────────────────────────
# "Hoje" para calcular recência, idade e tempo de cadastro. None = dia seguinte à última venda
DATA_REFERENCIA = '2026-06-01'

# ── Geografia ───────────────────────────────────────────────────────────────
FILTRO_ESTADO = None        # ex.: 'GO' limita o Notebook 06 a um estado; None = todos
ESTADO_FOCO = 'GO'          # recorte detalhado do Notebook 06; None = estado com mais clientes
CIDADE_FOCO = 'Goiânia'     # None = todas as cidades do estado em foco

# ── Territórios ─────────────────────────────────────────────────────────────
N_TERRITORIOS = 4           # de 2 a 8
TOLERANCIA = 0.15           # desvio máximo da média, em clientes e em receita

# ── Carteiras ───────────────────────────────────────────────────────────────
TAMANHO_CARTEIRA = 30       # clientes por carteira, aproximado (Notebook 08)
