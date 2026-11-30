[PYTHON_BADGE]: https://img.shields.io/badge/Python-3.10-blue?style=for-the-badge&logo=python&logoColor=lightskyblue
[TKINTER_BADGE]: https://img.shields.io/badge/GUI-Tkinter-orange?style=for-the-badge
[CSV_BADGE]: https://img.shields.io/badge/Dados-CSV-4caf82?style=for-the-badge
[PRS_BADGE]: https://img.shields.io/badge/PRs-welcome-green?style=for-the-badge
[LICENSE__BADGE]: https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge

<h1 align="center" style="font-weight: bold;">Sistema de Gestão de Biblioteca 📚</h1>

![python][PYTHON_BADGE]
![tkinter][TKINTER_BADGE]
![csv][CSV_BADGE]
![prs][PRS_BADGE]
![license][LICENSE__BADGE]

<details open="open">
<summary>Índice</summary>
  
- [Como começar](#started)
  - [Pré-requisitos](#prerequisites)
  - [Clonar o repositório](#cloning)
  - [Ficheiros de dados](#data-files)
  - [Executar](#starting)
- [Funcionalidades e menus](#routes)
  - [1) Acervo](#acervo-detail)
  - [2) Empréstimos](#loans-detail)
  - [3) Utilizadores](#users-detail)
- [Estrutura do projeto](#structure)
- [Limitações conhecidas](#limits)
- [Contribuir](#contribute)
  
</details>

<p align="justify">
  <b>Projeto de curso - Aplicação em Python para gerir o acervo, os utilizadores e os empréstimos de uma biblioteca, com interface de terminal (CLI) e interface gráfica (Tkinter). Os dados são persistidos localmente em ficheiros CSV.</b>
</p>

<h2 id="started">🚀 Como começar</h2>

Instruções para configurar e executar o projeto localmente.

<h3 id="prerequisites">Pré-requisitos</h3>

- [Python 3.10 ou superior](https://www.python.org/downloads/) (o código utiliza a estrutura `match/case`)
- **Tkinter** (para a interface gráfica; já vem incluído por defeito no Python para Windows e macOS). No Linux (Debian/Ubuntu), instale com:
  ```bash
  sudo apt install python3-tk
  ```
- [Git](https://git-scm.com)

> **Nota:** O projeto utiliza apenas bibliotecas nativas do Python (`csv`, `os`, `datetime`, `tkinter`), não sendo necessário instalar dependências externas via `pip`.

<h3 id="cloning">Clonar o repositório</h3>

```bash
git clone https://github.com/karlafelopes/gestaoBiblioteca_py.git
```

<h3 id="data-files">Ficheiros de dados</h3>

A persistência de dados é feita através de três ficheiros CSV na raiz do projeto. Os ficheiros **não possuem linha de cabeçalho** e seguem a seguinte estrutura de colunas:

| Ficheiro | Colunas |
|----------|---------|
| `livros.csv` | `isbn, titulo, autor, qnt` |
| `usuarios.csv` | `nif, nome, email, telefone` |
| `emprestimo.csv` | `contId, isbn, qnt_emprestado, nif, data_requisicao, data_dev_prevista, emprestado` |

Exemplo de conteúdo em `livros.csv`:

```csv
9789720058249,A Palavra Mágica,Isabel Allende,1
9789722551380,O Sopro Do Tempo,Jeffrey Archer,2
```

Caso os ficheiros não existam aquando da execução, a aplicação inicia com listas vazias e cria os ficheiros automaticamente ao gravar o primeiro registo.

<h3 id="starting">Executar</h3>

Aceda à pasta do repositório antes de executar (os ficheiros CSV são lidos e gravados no diretório atual):

```bash
cd gestaoBiblioteca_py
```

**Versão gráfica (Tkinter):**

```bash
python main_tk.py
```

**Versão de terminal (CLI):**

```bash
python __main__.py
```

<h2 id="routes">📍 Funcionalidades e menus</h2>

Menu principal da versão de terminal (CLI):

```text
##MENU PRINCIPAL##
1) Acervo
2) Empréstimos
3) Utilizadores
0) Sair
```

Na versão gráfica (`main_tk.py`), as mesmas três áreas estão organizadas numa barra lateral com tabelas interativas, pesquisa rápida, formulários modais e caixas de confirmação.

| Secção | Descrição |
|--------|-----------|
| <kbd>1) Acervo</kbd> | Gestão de livros e stock, ver [detalhes](#acervo-detail) |
| <kbd>2) Empréstimos</kbd> | Registo e devolução de livros, ver [detalhes](#loans-detail) |
| <kbd>3) Utilizadores</kbd> | Gestão de leitores/utilizadores, ver [detalhes](#users-detail) |

<h3 id="acervo-detail">1) Acervo</h3>

| Ação | Descrição |
|------|-----------|
| Listar livro | Apresenta todos os livros registados no acervo |
| Procurar livro | Pesquisa por Título, Autor(a) ou ISBN |
| Registar livro | Adiciona um novo livro; se o ISBN já existir com o mesmo título e autor, incrementa a quantidade de exemplares |
| Atualizar livro | Permite editar ISBN, título, autor(a) ou quantidade de exemplares |
| Remover livro | Elimina o livro do acervo mediante confirmação |

<h3 id="loans-detail">2) Empréstimos</h3>

| Ação | Descrição |
|------|-----------|
| Listar empréstimos | Lista todos os empréstimos ativos no sistema |
| Registar empréstimo | Valida a existência do livro, do utilizador e do stock disponível, descontando a quantidade emprestada |
| Devolução | Regista a devolução pelo ISBN, repõe a quantidade no acervo e remove o empréstimo da lista ativa |

<h3 id="users-detail">3) Utilizadores</h3>

| Ação | Descrição |
|------|-----------|
| Listar utilizador | Apresenta todos os utilizadores registados |
| Registar utilizador | Cria um novo utilizador (o **NIF** funciona como identificador único) |
| Remover utilizador | Remove o utilizador do sistema mediante confirmação |

**Regras de validação do sistema**

| Campo | Regra aplicada |
|-------|----------------|
| **ISBN** | Exatamente 13 dígitos numéricos (hífenes são removidos automaticamente) |
| **NIF** | Exatamente 9 dígitos numéricos |
| **Telefone** | Exatamente 9 dígitos numéricos |
| **E-mail** | Deve conter `@` e `.` |
| **Datas** | Formato `DD/MM/AAAA`; não permite datas anteriores ao dia atual |

<h2 id="structure">🗂️ Estrutura do projeto</h2>

```text
gestaoBiblioteca_py/
├── __main__.py            # Ponto de entrada da versão CLI (terminal)
├── main_tk.py             # Ponto de entrada da versão GUI (Tkinter)
├── ClassesBiblioteca.py   # Modelos, lógica de negócio, validações e manipulação CSV
├── estilo.py              # Paleta de cores e tipografia da interface Tkinter
├── livros.csv             # Base de dados CSV do acervo
├── usuarios.csv           # Base de dados CSV dos utilizadores
└── emprestimo.csv         # Base de dados CSV dos empréstimos
```

| Classe | Responsabilidade |
|--------|------------------|
| `Livro` / `Acervo` | Representação do livro e operações CRUD sobre o acervo |
| `User` / `GestaoUser` | Representação do utilizador e gestão de registos |
| `EmprestimoLivro` / `GestaoEmprestimo` | Representação do empréstimo e controlo de requisições/devoluções |

<h2 id="limits">⚠️ Limitações conhecidas</h2>

Este projeto foi desenvolvido com fins didáticos e apresenta alguns pontos de melhoria:

- A devolução remove o registo da lista, não mantendo um histórico de empréstimos já concluídos.
- A devolução é processada pelo ISBN; caso existam múltiplos empréstimos ativos do mesmo livro, será devolvido o primeiro encontrado.
- Não existe verificação de empréstimos ativos antes de remover um livro ou um utilizador.
- Na versão CLI, a pesquisa por título ou autor exige correspondência exata e retorna apenas o primeiro resultado.
- Não existe cálculo automático de dias de atraso ou multas.


<h2 id="contribute">📫 Contribuir</h2>

Contribuições, sugestões e melhorias são sempre bem-vindas! Para colaborar:

1. `git clone https://github.com/karlafelopes/gestaoBiblioteca_py.git`
2. `git checkout -b feature/NOME-DA-FEATURE`
3. Faça commit das suas alterações seguindo um padrão claro de mensagens
4. Abra um **Pull Request** descrevendo o problema resolvido ou a funcionalidade adicionada (inclua capturas de ecrã caso haja alterações na interface gráfica)

<h3>Documentação útil</h3>

- [📝 Como criar um Pull Request](https://www.atlassian.com/br/git/tutorials/making-a-pull-request)
- [💾 Padrão de commits](https://gist.github.com/joshbuchea/6f47e86d2510bce28f8e7f42ae84c716)
