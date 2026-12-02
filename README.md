# 🚗 Dashboard de Carros Usados

Dashboard interativo desenvolvido em Python e Streamlit para a disciplina de Introdução à Programação em Python da UNIVALI. O projeto permite explorar, comparar e cadastrar veículos usados na Índia, além de gerenciar favoritos.

**Membros:** Felipe Domingues, Pedro Knies e Rafael Rosa.

**Dataset:** CarDekho (Kaggle) — `carros-usados.csv`.

**Aplicação publicada:** [Acessar dashboard](https://dashboard-carros-usados.streamlit.app/)

---

## 🛠️ Tecnologias utilizadas

- **Python:** processamento dos dados e regras da aplicação.
- **Streamlit:** interface interativa e publicação no Streamlit Community Cloud.
- **CSV:** armazenamento dos veículos e favoritos.
- **Git e GitHub:** versionamento e colaboração.
- **Bibliotecas padrão do Python:** `csv`, `pathlib` e `statistics`.

---

## 📊 Trabalho M2

O objetivo inicial foi desenvolver um dashboard para leitura, tratamento e visualização dos dados de veículos usados.

### Funcionalidades

- Leitura do CSV e conversão de valores numéricos.
- Exibição de seis métricas:
  - Total de carros.
  - Preço médio.
  - Preço mediano.
  - Quilometragem média.
  - Ano médio.
  - Combustível mais comum.
- Classificação dos veículos em faixas de preço.
- Tabela com nomes de colunas legíveis.
- Busca por modelo sem distinção entre maiúsculas e minúsculas.
- Filtro por combustível.
- Utilização conjunta da busca e dos filtros.
- Mensagem quando não há resultados.
- Cadastro de novos veículos, gravados no CSV.
- Organização do código em funções e módulos.

Os preços são apresentados em rúpias indianas (₹). Um lakh equivale a 100.000 rúpias.

---

## 🚀 Trabalho M3

**Membros no M3:** Felipe Domingues, Pedro Knies e Rafael Rosa.

O M3 tem como objetivo evoluir o dashboard desenvolvido no M2, preservando suas funcionalidades e aplicando os conceitos de dicionários, manipulação de arquivos, coleções, list comprehension e orientação a objetos.

### O que mudou no app

#### ⭐ Sistema de favoritos

- Adicionar veículos aos favoritos.
- Atribuir notas de 1 a 5 estrelas.
- Inserir comentários sobre os veículos.
- Editar avaliações e comentários.
- Remover veículos dos favoritos.
- Filtrar a tabela para visualizar somente veículos favoritados.

Os favoritos são armazenados no arquivo `favoritos.csv`, criado automaticamente quando necessário.

#### 🔎 Novos filtros

- Seleção de um intervalo de anos dos veículos.
- Visualização exclusiva dos veículos favoritos.
- Utilização dos novos filtros em conjunto com os filtros do M2.

#### 📈 Ordenação de veículos

Possibilidade de ordenar os veículos de forma crescente ou decrescente pelos seguintes campos:

- Preço.
- Ano.
- Quilometragem.
- Consumo.
- Potência.
- Modelo.

#### 🔄 Comparação de marcas por combustível

Permite selecionar dois tipos de combustível e visualizar:

- Marcas presentes nos dois tipos de combustível.
- Marcas exclusivas do primeiro combustível.
- Marcas exclusivas do segundo combustível.
- Total de marcas distintas.

---

## 📚 Conceitos utilizados e justificativas

### 1. Dicionários: `.items()`, `.keys()` e `.values()`

Os dicionários são utilizados para representar os veículos, organizar os favoritos, armazenar métricas e definir os nomes das colunas da tabela.

- `.items()`: utilizado para percorrer as chaves e os valores do mapeamento das colunas.
- `.keys()`: utilizado para obter as opções disponíveis de ordenação.
- `.values()`: utilizado para acessar os objetos armazenados no dicionário de favoritos.

**Justificativa:** os dicionários permitem organizar os dados de maneira estruturada, facilitando o acesso às informações por meio de suas chaves.

### 2. Alteração e remoção de dicionários

O método `.update()` é utilizado para acrescentar informações relacionadas às avaliações dos veículos durante a montagem da tabela.

O comando `del` é utilizado para remover um veículo do dicionário de favoritos.

**Justificativa:** esses recursos permitem modificar e excluir informações de maneira simples, sem a necessidade de reconstruir todo o dicionário.

### 3. Utilização de `.copy()`

O método `.copy()` é utilizado na função `montar_tabela()`, localizada no arquivo `app.py`.

**Justificativa:** permite modificar a representação dos veículos na tabela sem alterar os dados originais carregados do dataset.

### 4. CRUD em arquivos

Foi implementado um CRUD completo para o gerenciamento dos favoritos, utilizando um arquivo CSV.

| Operação | Função | Descrição |
| --- | --- | --- |
| Create | `adicionar_favorito()` | Adiciona um veículo aos favoritos. |
| Read | `ler_favoritos()` | Carrega os favoritos armazenados. |
| Update | `atualizar_favorito()` | Atualiza a nota e o comentário. |
| Delete | `remover_favorito()` | Remove um veículo dos favoritos. |

A função `salvar_favoritos()` é responsável pela gravação dos registros no arquivo CSV.

Caso o arquivo ainda não exista, a função `ler_favoritos()` trata a exceção `FileNotFoundError` e retorna um dicionário vazio.

**Justificativa:** a manipulação de arquivos permite armazenar os favoritos entre execuções locais da aplicação, sem a necessidade de utilizar um banco de dados.

### 5. List comprehension

A list comprehension é utilizada em diferentes partes dos arquivos `dados.py` e `app.py`.

Suas principais aplicações são:

- Filtragem dos veículos.
- Busca de registros.
- Extração de valores para cálculos.
- Construção de listas de veículos disponíveis para favoritar.

**Justificativa:** permite criar e filtrar listas de maneira mais concisa, reduzindo a quantidade de código e facilitando sua leitura.

### 6. Tuplas e sets

#### Tuplas

A função `menor_e_maior()` retorna dois valores, que são desempacotados na aplicação.

Esse recurso é utilizado para identificar o menor e o maior ano dos veículos disponíveis no dataset.

**Justificativa:** permite retornar múltiplos valores em uma única função, evitando a criação de funções separadas para informações relacionadas.

#### Sets

Os conjuntos são utilizados para armazenar valores sem repetição, através de `set()` e `.add()`.

Também são utilizados na comparação de marcas por combustível, aplicando as seguintes operações:

| Operação | Operador | Finalidade |
| --- | --- | --- |
| União | `\|` | Identificar todas as marcas distintas. |
| Interseção | `&` | Identificar marcas em comum. |
| Diferença | `-` | Identificar marcas exclusivas. |

**Justificativa:** os conjuntos facilitam a eliminação de valores duplicados e a comparação entre diferentes grupos de informações.

### 7. Sorted com lambda

A função `ordenar_carros()`, localizada no arquivo `dados.py`, utiliza `sorted()` em conjunto com `lambda`.

Esse recurso permite ordenar os veículos dinamicamente de acordo com o campo selecionado pelo usuário.

**Justificativa:** permite realizar a ordenação dos registros de maneira simples e flexível, sem a necessidade de implementar manualmente um algoritmo de ordenação para cada campo.

---

## 🏆 Bônus POO — Programação Orientada a Objetos

Foi criada a classe `Favorito`, localizada no arquivo `src/favoritos.py`, responsável por representar um veículo favoritado e sua respectiva avaliação.

### Atributos

- `id_carro`: identificador do veículo.
- `nome`: nome do veículo.
- `nota`: avaliação atribuída pelo usuário.
- `comentario`: comentário sobre o veículo.

### Métodos

| Método | Responsabilidade |
| --- | --- |
| `__init__()` | Inicializa os atributos do objeto. |
| `atualizar()` | Atualiza a nota e o comentário. |
| `estrelas()` | Representa visualmente a nota em estrelas. |
| `para_linha()` | Converte o objeto em um dicionário para gravação no CSV. |
| `__str__()` | Retorna uma representação textual do favorito. |

### Justificativa

A classe `Favorito` foi criada para centralizar os atributos e comportamentos relacionados aos veículos favoritos.

A utilização da orientação a objetos proporciona:

- Melhor organização do código.
- Redução da repetição de código.
- Centralização das responsabilidades.
- Facilidade de manutenção.
- Reutilização dos métodos.

Os métodos da classe são utilizados diretamente pela aplicação e pelas funções responsáveis pela manipulação do arquivo CSV.

---

## 📁 Estrutura do projeto

```text
Dashboard-carros-usados/
│
├── src/
│   ├── app.py
│   ├── dados.py
│   ├── favoritos.py
│   ├── carros-usados.csv
│   └── favoritos.csv
│
├── .gitignore
├── requirements.txt
└── README.md
```

### Responsabilidade dos arquivos

| Arquivo | Responsabilidade |
| --- | --- |
| `app.py` | Interface da aplicação desenvolvida com Streamlit. |
| `dados.py` | Leitura, tratamento, métricas, buscas, filtros e ordenação dos dados. |
| `favoritos.py` | Classe Favorito e funções responsáveis pelo CRUD. |
| `carros-usados.csv` | Dataset com os registros dos veículos. |
| `favoritos.csv` | Armazenamento dos veículos favoritos, gerado automaticamente. |
| `requirements.txt` | Dependências necessárias para executar o projeto. |
| `README.md` | Documentação do projeto. |

---

## 💻 Como executar o projeto localmente

### Pré-requisitos

- Python instalado.
- Pip instalado.
- Git instalado (opcional).

Baixe ou clone o repositório e abra o terminal na pasta do projeto.

### Linux

Crie um ambiente virtual:

```bash
python3 -m venv .venv
```

Ative o ambiente virtual:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute a aplicação:

```bash
streamlit run src/app.py
```

### Windows (PowerShell)

Crie um ambiente virtual:

```powershell
python -m venv .venv
```

Ative o ambiente virtual:

```powershell
.venv\Scripts\Activate.ps1
```

Instale as dependências:

```powershell
pip install -r requirements.txt
```

Execute a aplicação:

```powershell
streamlit run src/app.py
```

Após executar o projeto, acesse:

http://localhost:8501

---

## 🌐 Aplicação publicada

O projeto está disponível através do Streamlit Community Cloud.

[Acessar Dashboard de Carros Usados](https://dashboard-carros-usados.streamlit.app/)

---

## 📌 Como utilizar

1. Consulte as métricas gerais do dashboard.
2. Utilize a busca para encontrar veículos pelo modelo.
3. Selecione os filtros de combustível e ano.
4. Escolha o campo e o sentido da ordenação.
5. Adicione veículos aos favoritos.
6. Atribua notas e comentários aos veículos.
7. Edite ou remova favoritos existentes.
8. Utilize o filtro para visualizar somente os favoritos.
9. Compare as marcas disponíveis entre diferentes combustíveis.
10. Cadastre novos veículos através do formulário disponível na aplicação.

---

## 💾 Armazenamento de dados

O projeto utiliza arquivos CSV para armazenar os veículos e seus respectivos favoritos, sem a utilização de um banco de dados externo.

Na aplicação publicada no Streamlit Community Cloud, os arquivos podem ser compartilhados entre usuários e suas alterações não possuem garantia de permanência após reinicializações ou novas publicações.

---

## 👨‍💻 Desenvolvedores

- Felipe Domingues
- Pedro Knies
- Rafael Rosa

---

## 🎓 Informações acadêmicas

- **Instituição:** Universidade do Vale do Itajaí — UNIVALI.
- **Curso:** Análise e Desenvolvimento de Sistemas.
- **Disciplina:** Introdução à Programação em Python.
- **Trabalho:** M2 e M3.
- **Semestre:** 2026/2.

---

Projeto desenvolvido para fins acadêmicos, com o objetivo de aplicar e consolidar os conhecimentos adquiridos durante a disciplina de Introdução à Programação em Python.
