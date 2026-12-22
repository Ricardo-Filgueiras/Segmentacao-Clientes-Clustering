# 🎯 Segmentação de Clientes: Do Registro Bruto à Inteligência de Personas

[![Python](https://img.shields.io/badge/Python-3.13-blue)](https://www.python.org/)
[![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange)](https://scikit-learn.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-lightgrey)](https://pandas.pydata.org/)
[![Status](https://img.shields.io/badge/Status-Concluído-green)](#)

## 📖 A História do Projeto
No varejo moderno, dados são abundantes, mas o conhecimento é escasso. Tratar cada cliente como um número médio em uma planilha é um erro estratégico que corrói a margem de lucro e ignora o comportamento humano.

Este projeto não é apenas uma aplicação de algoritmos; é um **framework de descoberta**. Através de uma jornada em 8 capítulos (notebooks), transformamos registros anônimos de vendas em histórias de consumidores reais, permitindo que o time de marketing pare de "atirar para todos os lados" e passe a agir com precisão cirúrgica. A segunda metade da jornada leva essa análise para o mapa: onde estão os clientes e como dividi-los em territórios e carteiras.

---

## 🚀 A Jornada Analítica (Storytelling)

### 🧱 Capítulo 1: O Alicerce (ETL & Engenharia)
Nesta fase, focamos em dar contexto aos dados. Unificamos tabelas isoladas de Produtos, Clientes e Vendas para criar um "Dataset Mestre". 
- **O que fizemos:** Criamos variáveis como *Idade do Cliente*, *Tempo de Casa (Tenure)* e *Sensibilidade Promocional*.
- **Insight:** Transformar IDs anônimos em perfis enriquecidos com localização e preferências de categoria.

### 📊 Capítulo 2: A Métrica de Ouro (RFM)
Aqui, traduzimos comportamento em números comparáveis através da metodologia **RFM**:
- **Recência (R):** Há quanto tempo ele não aparece?
- **Frequência (F):** Com que constância ele confia na marca?
- **Valor Monetário (M):** Qual o retorno financeiro total?
- **O que fizemos:** Tratamento agressivo de *Outliers* (removendo "baleias" que distorciam a média) e normalização de escalas via `StandardScaler`.

### 🧠 Capítulo 3: O Nascimento das Personas (Clustering)
Utilizando o algoritmo **K-Means** e o *Método do Cotovelo*, identificamos os agrupamentos naturais da base.
- **O que fizemos:** Definimos 3 grupos estratégicos (Campeões, Potenciais e Hibernando).
- **Insight:** Verificamos que os números contam uma história de engajamento que vai muito além do simples "gastou muito".

### 🧪 Capítulo 4: Além do Financeiro (Spinoff Experimental)
Expandimos a visão para incluir dados **Psicográficos**.
- **O que fizemos:** Adicionamos *Idade* e *Sensibilidade a Descontos* ao modelo.
- **Descoberta:** Identificamos o "VIP Sensível" — clientes que gastam muito, mas exigem mimos exclusivos para manter a fidelidade.

### 🌎 Capítulo 5: Personas no Território
Cruzamos as personas com a localização dos clientes.
- **O que fizemos:** Análise por estado e cidade, com faturamento regional e concentração de cada persona.

### 🗺️ Capítulo 6: Segmentação Geográfica
Usamos apenas as coordenadas para encontrar agrupamentos no mapa.
- **O que fizemos:** Mapas interativos, DBSCAN (raio de 50 km) e K-Means com número fixo de regiões.
- **Insight:** O DBSCAN encontrou 8 aglomerados, um por cidade. O K-Means formou 4 regiões desiguais: a maior tem 3,7× os clientes da menor.

### 🧭 Capítulo 7: Territórios Equilibrados
Juntamos cidades inteiras em territórios comerciais com carga parecida.
- **O que fizemos:** Avaliamos as 1.701 divisões possíveis e escolhemos a de menor distância entre as que têm desvio de até 15% em clientes e receita.
- **Resultado:** RS + SC, PR + SP, RJ + MG e GO + BA, com desvio máximo de 12%. O custo é uma distância média maior (265 km, contra 166 km) e 183 clientes trocando de responsável.

### 📍 Capítulo 8: Carteiras por Localização
Descemos ao endereço: clientes próximos ficam com o mesmo responsável.
- **O que fizemos:** Dividimos cada aglomerado em zonas compactas, com cerca de 30 clientes por carteira.
- **Resultado:** 16 carteiras, duas por cidade, com 26 a 37 clientes e distância média de 4,2 km ao centro.

> ⚠️ A base incluída é simulada: os resultados demonstram o método, não conclusões de negócio. As distâncias são em linha reta.

---

## 🖥️ Apresentação

O arquivo [`apresentar.html`](apresentar.html) resume a parte geográfica em 11 slides. Baixe e abra no navegador (precisa de internet).

O slide 10 mostra o mapa das carteiras na janela inteira, com botões de zoom por cidade. Para ir direto a ele, acrescente `#/s-carteiras` ao endereço.

---

## 👥 Meet the Personas: Matriz de Ação

| Persona | Gatilho de Negócio | Ação Recomendada | Canal de Comunicação |
| :--- | :--- | :--- | :--- |
| **🥇 Campeões (VIPs)** | Valor Monetário Alto + Recência Baixa | Programa de Fidelidade e Acesso Antecipado. | WhatsApp VIP / Concierge |
| **🚀 Potenciais** | Frequência em crescimento + Recência Baixa | Cupom para 2ª/3ª compra e Cross-sell. | Notificação Push / E-mail |
| **💤 Hibernando** | Recência aumentando (>30 dias) | Campanha "Sentimos sua falta" com desconto agressivo. | E-mail Marketing / SMS |

---

## 🛠️ Stack Tecnológica

- **Linguagem:** Python 3.13
- **Análise de Dados:** Pandas, NumPy
- **Machine Learning:** Scikit-Learn (K-Means, DBSCAN, StandardScaler)
- **Otimização:** SciPy
- **Visualização:** Matplotlib, Seaborn, Plotly (3D e mapas), Folium
- **Apresentação:** Reveal.js, Leaflet

---

## ⚙️ Como Executar

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/Ricardo-Filgueiras/Segmentacao-Clientes-Clustering.git
   cd Segmentacao-Clientes-Clustering
   ```

2. **Prepare o ambiente** com o [uv](https://docs.astral.sh/uv/), que instala o Python 3.13 e as dependências do `pyproject.toml`:
   ```bash
   uv sync
   ```

   Sem o uv, com o Python 3.13 já instalado:
   ```bash
   python -m venv .venv
   # No Windows:
   .\.venv\Scripts\activate
   # No Linux/Mac:
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Siga a história:**
   Abra a pasta `notebooks/` no VS Code ou no Jupyter, selecione o ambiente `.venv` e rode os notebooks na ordem numérica (`01` ao `08`).

### Arquivos gerados

Ficam em `data/`, ou na pasta definida em `PASTA_DADOS`:

| Arquivo | Notebook | Conteúdo |
| :--- | :--- | :--- |
| `df_clientes_header.csv` | 01 | Atributos de cada cliente |
| `df_rfm_final.csv`, `df_rfm_scaled.csv` | 02 | RFM original e normalizado |
| `df_clustered_final.csv` | 03 | Persona de cada cliente |
| `campanha_reativacao_hoje.csv` | 03 | Clientes para reativação |
| `df_clientes_geo.csv` | 06 | Aglomerado e região |
| `df_clientes_territorios.csv` | 07 | Território e quem muda de responsável |
| `df_clientes_carteiras.csv` | 08 | Carteira de cada cliente |

---

## 🔄 Como Usar com Outro Dataset

1. Coloque os arquivos em uma pasta, por exemplo `data/mydata/` (fora do Git):

   | Arquivo | Colunas obrigatórias | Opcionais |
   | :--- | :--- | :--- |
   | `df_clientes.csv` | `cliente_id`, `cidade`, `estado`, `latitude`, `longitude` | `nome`, `cep`, `data_nascimento`, `data_cadastro` |
   | `df_vendas.csv` | `cliente_id`, `data_venda`, `qtd_vendida`, `preco_praticado` | `pedido_id`, `produto_id` |
   | `df_produtos.csv` (opcional) | `produto_id` | `nome`, `categoria`, `preco_base` |

2. Ajuste `notebooks/config.py`: `PASTA_DADOS`, `DATA_REFERENCIA`, formato dos CSVs, nomes de colunas, número de territórios e tamanho das carteiras.
3. Reinicie o kernel e rode os notebooks na ordem: `01`, `02`, `03`, `05`, `06`, `07`, `08` (o `04` é experimental).

Use `cliente_id` único, coordenadas em graus decimais e `preco_praticado` unitário. Inclua `pedido_id` se os pedidos tiverem vários itens; sem ele, cada linha conta como uma compra.

Se faltar uma coluna ou houver valores inválidos, o Notebook 01 para e lista os problemas. A apresentação (`apresentar.html`) não é atualizada automaticamente.

> ⚠️ Com dados reais, os notebooks salvam nomes e localização de clientes nas saídas. Limpe as saídas antes de commitar. Também não commite `apresentar.html` com dados reais: ele guarda os clientes dentro do próprio arquivo.

---
*Desenvolvido como um estudo de caso prático para Marketing Analytics e Data Science.*
