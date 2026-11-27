[LICENSE__BADGE]: https://img.shields.io/github/license/Fernanda-Kipper/Readme-Templates?style=for-the-badge
[PYTHON_BADGE]:https://img.shields.io/badge/Python-3.11.9-blue?style=for-the-badge&logo=python&logoColor=lightskyblue
[TKINTER_BADGE]: https://img.shields.io/badge/GUI-Tkinter-orange?style=for-the-badge
[CSV_BADGE]: https://img.shields.io/badge/Dados-CSV-4caf82?style=for-the-badge
[PRS_BADGE]:https://img.shields.io/badge/PRs-welcome-green?style=for-the-badge


<h1 align="center" style="font-weight: bold;">Sistema de Gestão de Biblioteca 📚</h1>

![python][PYTHON_BADGE]
![tkinter][TKINTER_BADGE]
![csv][CSV_BADGE]
![prs][PRS_BADGE]

<details open="open">
<summary>Índice</summary>
  
- [Como começar](#started)
  - [Pré-requisitos](#prerequisites)
  - [Clonar o repositório](#cloning)
  - [Ficheiros de dados](#data-files)
  - [Executar](#starting)
- [Funcionalidades e menus](#routes)
  - [Acervo](#acervo-detail)
  - [Utilizadores](#users-detail)
  - [Empréstimos](#loans-detail)
- [Estrutura do projeto](#structure)
- [Limitações conhecidas](#limits)
- [Contribuir](#contribute)
  
</details>

<p align="center">
  <b>Projeto de curso - Aplicação em Python para gerir o acervo, os utilizadores e os empréstimos de uma biblioteca, com interface de terminal (CLI) e interface gráfica (Tkinter). Os dados são guardados em ficheiros CSV, sem necessidade de base de dados.</b>
</p>

<h2 id="started">🚀 Como começar</h2>

Instruções para executar o projeto localmente.

<h3 id="prerequisites">Pré-requisitos</h3>

- [Python 3.10 ou superior](https://www.python.org/downloads/) (o código usa `match/case`)
- Tkinter, para a versão gráfica. Já vem incluído no Python para Windows e macOS. No Linux (Debian/Ubuntu):
  ```bash
  sudo apt install python3-tk
  ```
- [Git](https://git-scm.com)

Não há dependências externas, por isso não é preciso `pip install`.

<h3 id="data-files">Ficheiros de dados</h3>

How to clone your project

```bash
git clone [https://github.com/<karlafelopes>/<gestaoBiblioteca_py](https://github.com/karlafelopes/gestaoBiblioteca_py.git)
```

<h3>Environment Variables</h2>

Os dados ficam em três ficheiros CSV, na mesma pasta do projeto. Os ficheiros **não têm linha de cabeçalho** e as colunas estão por esta ordem:

| Ficheiro | Colunas |
|----------|---------|
| `livros.csv` | `isbn, titulo, autor, qnt` |
| `usuarios.csv` | `nif, nome, email, telefone` |
| `emprestimo.csv` | `contId, isbn, qnt_emprestado, nif, data_requisicao, data_dev_prevista, emprestado` |

Exemplo de `livros.csv`:

```csv
9789720058249,A Palavra Mágica,Isabel Allende,1
9789722551380,O Sopro Do Tempo,Jeffrey Archer,2
```

Os ficheiros incluídos no repositório têm dados de exemplo. Se não existirem, a aplicação arranca com listas vazias e cria-os ao gravar o primeiro registo.


<h3 id="starting">Executar</h3>

Execute sempre a partir da pasta do projeto, porque os CSV são lidos e gravados no diretório atual.

```bash
cd <nome-do-repositorio>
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

Menu principal da versão CLI:

```
##MENU PRINCIPAL##
1) Acervo
2) Empréstimos
3) Utilizadores
0) Sair
```

Na versão gráfica, as mesmas três secções estão num menu lateral, com tabelas, formulários e caixas de confirmação.

| Opção | Descrição |
|-------|-----------|
| <kbd>1) Acervo</kbd> | gestão dos livros, ver [detalhes](#acervo-detail) |
| <kbd>2) Empréstimos</kbd> | registo e devolução de empréstimos, ver [detalhes](#loans-detail) |
| <kbd>3) Utilizadores</kbd> | gestão dos utilizadores, ver [detalhes](#users-detail) |

h3 id="acervo-detail">1) Acervo</h3>

| Ação | Descrição |
|------|-----------|
| Listar livro | mostra todos os livros do acervo |
| Procurar livro | pesquisa por título, autor(a) ou ISBN |
| Registar livro | cria um livro; se o ISBN já existir com o mesmo título e autor, soma mais um exemplar |
| Atualizar livro | edita ISBN, título, autor(a) ou quantidade de exemplares |
| Remover livro | remove o livro, com confirmação |

<h3 id="users-detail">3) Utilizadores</h3>

| Ação | Descrição |
|------|-----------|
| Listar utilizador | mostra todos os utilizadores |
| Registar utilizador | cria um utilizador; o **NIF** é único e não aceita duplicados |
| Remover utilizador | remove o utilizador, com confirmação |

<h3 id="loans-detail">2) Empréstimos</h3>

| Ação | Descrição |
|------|-----------|
| Listar empréstimos | mostra todos os empréstimos registados |
| Registar empréstimo | valida o livro, o utilizador e os exemplares disponíveis, e desconta do stock |
| Devolução | devolve o livro, repõe o stock e remove o empréstimo da lista |

**Validações aplicadas em todo o sistema**

| Campo | Regra |
|-------|-------|
| ISBN | exatamente 13 dígitos (os hífenes são ignorados) |
| NIF | exatamente 9 dígitos |
| Telefone | exatamente 9 dígitos |
| E-mail | tem de conter `@` e `.` |
| Datas | formato `DD/MM/AAAA`; não aceita datas passadas |


<h2 id="structure">🗂️ Estrutura do projeto</h2>

```
.
├── __main__.py            # Versão CLI (menus no terminal)
├── main_tk.py             # Versão GUI (Tkinter)
├── ClassesBiblioteca.py   # Classes, regras de negócio e validações
├── livros.csv             # Dados do acervo
├── usuarios.csv           # Dados dos utilizadores
└── emprestimo.csv         # Dados dos empréstimos
```

| Classe | Responsabilidade |
|--------|------------------|
| `Livro` / `Acervo` | modelo de um livro e gestão do acervo |
| `User` / `GestaoUser` | modelo de um utilizador e gestão dos utilizadores |
| `EmprestimoLivro` / `GestaoEmprestimo` | modelo de um empréstimo e gestão dos empréstimos |


<h2 id="limits">⚠️ Limitações conhecidas</h2>

Projeto com fins didáticos, ainda há funcionalidades que podem ser implementadas

- A devolução remove o empréstimo da lista, não existe histórico de empréstimos concluídos.
- A devolução é feita por ISBN (padrão com 13 digítos): com vários empréstimos do mesmo livro, é devolvido o primeiro ativo encontrado.
- Ao remover um livro ou utilizador, não se verifica se há empréstimos ativos associados.
- A pesquisa por título e autor exige correspondência exata e devolve apenas o primeiro resultado.
- Não há controlo de atrasos nem cálculo de multas.


<h2 id="contribute">📫 Contribuir</h2>

Sugestões e melhorias são bem-vindas! Para contribuir:

1. `git clone https://github.com/<karlafelopes>/<gestaoBiblioteca_py>.git`
2. `git checkout -b feature/NOME`
3. Siga o padrão de commits
4. Abra um Pull Request a explicar o problema resolvido ou a funcionalidade criada e, se houver alterações visuais, anexe capturas de ecrã. Depois, aguarde a revisão!

<h3>Documentação que pode ajudar</h3>

[📝 Como criar um Pull Request](https://www.atlassian.com/br/git/tutorials/making-a-pull-request)

[💾 Padrão de commits](https://gist.github.com/joshbuchea/6f47e86d2510bce28f8e7f42ae84c716)
