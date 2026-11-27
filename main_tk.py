import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from estilo import *

from ClassesBiblioteca import *


############################
# COMPONENTES REUTILIZÁVEIS
############################
def criar_botao(parent, texto, cor, comando):
    btn = tk.Button(
        parent, text=texto, command=comando, bg=cor, fg="white",
        activebackground=cor, activeforeground="white", bd=0,
        font=FONTE_BOTAO, padx=14, pady=8, cursor="hand2", relief="flat"
    )
    return btn


def abrir_formulario(parent, titulo, campos, ao_confirmar):

    janela = tk.Toplevel(parent)
    janela.title(titulo)
    janela.configure(bg=COR_CARD)
    janela.resizable(False, False)
    janela.transient(parent.winfo_toplevel())
    janela.grab_set()

    tk.Label(janela, text=titulo, font=FONTE_SUBTITULO, bg=COR_CARD,
              fg=COR_TEXTO).grid(row=0, column=0, columnspan=2, padx=24, pady=(22, 12), sticky="w")

    entradas = {}
    for i, (rotulo, chave, default) in enumerate(campos, start=1):
        tk.Label(janela, text=rotulo, bg=COR_CARD, fg=COR_TEXTO,
                 font=FONTE_NORMAL).grid(row=i, column=0, padx=(24, 10), pady=7, sticky="w")
        entrada = tk.Entry(janela, font=FONTE_NORMAL, width=30, relief="solid",
                            bd=1, highlightthickness=1, highlightbackground=COR_BORDA)
        entrada.insert(0, default or "")
        entrada.grid(row=i, column=1, padx=(0, 24), pady=7)
        entradas[chave] = entrada

    def confirmar():
        valores = {chave: ent.get().strip() for chave, ent in entradas.items()}
        if ao_confirmar(valores):
            janela.destroy()

    botoes = tk.Frame(janela, bg=COR_CARD)
    botoes.grid(row=len(campos) + 1, column=0, columnspan=2, pady=(8, 22))
    criar_botao(botoes, "Cancelar", COR_NEUTRO, janela.destroy).pack(side="left", padx=6)
    criar_botao(botoes, "Confirmar", COR_PRIMARIA, confirmar).pack(side="left", padx=6)

    if campos:
        entradas[campos[0][1]].focus_set()
    janela.bind("<Return>", lambda e: confirmar())
    return janela


def criar_tabela(parent, colunas):
    card = tk.Frame(parent, bg=COR_CARD, highlightbackground=COR_BORDA, highlightthickness=1)
    card.pack(fill="both", expand=True, padx=30, pady=(5, 20))

    tree = ttk.Treeview(card, columns=[c[0] for c in colunas], show="headings")
    for chave, titulo, largura in colunas:
        tree.heading(chave, text=titulo)
        tree.column(chave, width=largura, anchor="w")

    scrollbar = ttk.Scrollbar(card, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scrollbar.set)

    tree.pack(side="left", fill="both", expand=True, padx=(1, 0), pady=1)
    scrollbar.pack(side="right", fill="y")
    return tree


def cabecalho(parent, texto):
    topo = tk.Frame(parent, bg=COR_FUNDO)
    topo.pack(fill="x", padx=30, pady=(26, 14))
    tk.Label(topo, text=texto, bg=COR_FUNDO, fg=COR_TEXTO, font=FONTE_TITULO).pack(side="left")
    return topo


############################
# ACERVO
############################
class FrameAcervo(tk.Frame):
    def __init__(self, parent, acervo: Acervo):
        super().__init__(parent, bg=COR_FUNDO)
        self.acervo = acervo
        self._criar_widgets()

    def _criar_widgets(self):
        cabecalho(self, "Acervo de Livros")

        barra = tk.Frame(self, bg=COR_CARD, highlightbackground=COR_BORDA, highlightthickness=1)
        barra.pack(fill="x", padx=30, pady=(0, 12))

        self.tipo_busca = ttk.Combobox(barra, values=["Título", "Autor(a)", "ISBN"],
                                        state="readonly", width=12, font=FONTE_NORMAL)
        self.tipo_busca.current(0)
        self.tipo_busca.pack(side="left", padx=(10, 8), pady=10)

        self.entry_busca = tk.Entry(barra, font=FONTE_NORMAL, relief="flat", bg="#f8f9fb")
        self.entry_busca.pack(side="left", fill="x", expand=True, padx=(0, 10), pady=10, ipady=4)
        self.entry_busca.bind("<Return>", lambda e: self.procurar())

        criar_botao(barra, "Procurar", COR_PRIMARIA, self.procurar).pack(side="left", padx=(0, 6), pady=10)
        criar_botao(barra, "Limpar", COR_NEUTRO, self._limpar_pesquisa).pack(side="left", padx=(0, 10), pady=10)

        acoes = tk.Frame(self, bg=COR_FUNDO)
        acoes.pack(fill="x", padx=30)
        criar_botao(acoes, "+ Novo Livro", COR_SUCESSO, self.abrir_novo).pack(side="left")
        criar_botao(acoes, "Atualizar Livro", COR_PRIMARIA, self.abrir_atualizar).pack(side="left", padx=8)
        criar_botao(acoes, "Remover Livro", COR_PERIGO, self.remover).pack(side="left")

        self.tree = criar_tabela(self, [
            ("isbn", "ISBN", 140), ("titulo", "Título", 300),
            ("autor", "Autor(a)", 220), ("qnt", "Qtd. Exemplares", 120),
        ])

    def _limpar_pesquisa(self):
        self.entry_busca.delete(0, tk.END)
        self.atualizar_lista()

    def atualizar_lista(self, lista=None):
        for row in self.tree.get_children():
            self.tree.delete(row)
        livros = lista if lista is not None else self.acervo.lst_livro
        if not livros:
            self.tree.insert("", "end", values=("—", "Nenhum livro no acervo.", "—", "—"))
            return
        for livro in livros:
            self.tree.insert("", "end", values=(livro.isbn, livro.titulo, livro.autor, livro.qnt))

    def procurar(self):
        tipo = self.tipo_busca.get()
        termo = self.entry_busca.get().strip()
        if not termo:
            messagebox.showwarning("Aviso", "Digite um termo de pesquisa.")
            return

        if tipo == "Título":
            termo_fmt = termo.title()
            resultado = [l for l in self.acervo.lst_livro if l.titulo == termo_fmt]
            if not resultado:
                messagebox.showinfo("Procurar Livro", f"O livro '{termo_fmt}' não foi encontrado!")
        elif tipo == "Autor(a)":
            termo_fmt = termo.title()
            resultado = [l for l in self.acervo.lst_livro if l.autor == termo_fmt]
            if not resultado:
                messagebox.showinfo("Procurar Livro", f"Nenhum livro com o autor(a) '{termo_fmt}' foi encontrado!")
        else:
            isbn = termo.replace("-", "")
            if not validar_isbn(isbn):
                messagebox.showerror("ISBN inválido", "ISBN inválido! O ISBN deve conter apenas 13 números!")
                return
            resultado = [l for l in self.acervo.lst_livro if l.isbn == isbn]
            if not resultado:
                messagebox.showinfo("Procurar Livro", f"O livro com o ISBN '{isbn}' não foi encontrado!")

        self.atualizar_lista(resultado)

    def _linha_selecionada(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Aviso", "Selecione um livro na lista.")
            return None
        isbn = self.tree.item(sel[0], "values")[0]
        for livro in self.acervo.lst_livro:
            if livro.isbn == isbn:
                return livro
        return None

    def abrir_novo(self):
        def confirmar(valores):
            isbn = valores["isbn"].replace("-", "")
            if not validar_isbn(isbn):
                messagebox.showerror("ISBN inválido", "ISBN inválido! O ISBN deve conter apenas 13 números!")
                return False
            titulo = valores["titulo"].title()
            autor = valores["autor"].title()
            if not titulo or not autor:
                messagebox.showerror("Erro", "Título e Autor(a) são obrigatórios.")
                return False

            livro_acervo = None
            for elem in self.acervo.lst_livro:
                if elem.isbn == isbn:
                    livro_acervo = elem
                    break

            if livro_acervo:
                if livro_acervo.titulo == titulo and livro_acervo.autor == autor:
                    livro_acervo.qnt += 1
                    self.acervo.salvarCSV()
                    messagebox.showinfo("Sucesso",
                                         f"Livro com o ISBN {isbn} já existe. Mais um exemplar adicionado!")
                else:
                    messagebox.showerror("Erro", f"Título/Autor não coincidem com o registo do ISBN {isbn}")
                    return False
            else:
                novo_livro = Livro(isbn, titulo, autor, 1)
                self.acervo.lst_livro.append(novo_livro)
                self.acervo.salvarCSV()
                messagebox.showinfo("Sucesso", "Livro adicionado com sucesso!")

            self.atualizar_lista()
            return True

        abrir_formulario(self, "Novo Livro", [
            ("ISBN (13 dígitos):", "isbn", ""),
            ("Título:", "titulo", ""),
            ("Autor(a):", "autor", ""),
        ], confirmar)

    def abrir_atualizar(self):
        livro = self._linha_selecionada()
        if not livro:
            return

        def confirmar(valores):
            nv_isbn = valores["isbn"].replace("-", "")
            nv_titulo = valores["titulo"].title()
            nv_autor = valores["autor"].title()

            if not validar_isbn(nv_isbn):
                messagebox.showerror("ISBN inválido", "ISBN inválido! O ISBN deve conter apenas 13 números!")
                return False
            if not nv_titulo or not nv_autor:
                messagebox.showerror("Erro", "Título e Autor(a) são obrigatórios.")
                return False
            try:
                nv_qnt = int(valores["qnt"])
            except ValueError:
                messagebox.showerror("Erro", "Digite um número inteiro válido para a quantidade.")
                return False

            livro.isbn = nv_isbn
            livro.titulo = nv_titulo
            livro.autor = nv_autor
            livro.qnt = nv_qnt
            self.acervo.salvarCSV()
            messagebox.showinfo("Sucesso", "Livro atualizado com sucesso!")
            self.atualizar_lista()
            return True

        abrir_formulario(self, "Atualizar Livro", [
            ("ISBN:", "isbn", livro.isbn),
            ("Título:", "titulo", livro.titulo),
            ("Autor(a):", "autor", livro.autor),
            ("Quantidade de Exemplares:", "qnt", str(livro.qnt)),
        ], confirmar)

    def remover(self):
        livro = self._linha_selecionada()
        if not livro:
            return
        if messagebox.askyesno("Confirmar remoção",
                                f"Tem certeza que deseja remover o livro «{livro.titulo}»?"):
            self.acervo.lst_livro.remove(livro)
            self.acervo.salvarCSV()
            messagebox.showinfo("Sucesso", "Livro removido com sucesso!")
            self.atualizar_lista()


############################
# UTILIZADORES
############################
class FrameUtilizadores(tk.Frame):
    def __init__(self, parent, gestao_user: GestaoUser):
        super().__init__(parent, bg=COR_FUNDO)
        self.user = gestao_user
        self._criar_widgets()

    def _criar_widgets(self):
        cabecalho(self, "Utilizadores")

        acoes = tk.Frame(self, bg=COR_FUNDO)
        acoes.pack(fill="x", padx=30, pady=(0, 10))
        criar_botao(acoes, "+ Novo Utilizador", COR_SUCESSO, self.abrir_novo).pack(side="left")
        criar_botao(acoes, "Remover Utilizador", COR_PERIGO, self.remover).pack(side="left", padx=8)

        self.tree = criar_tabela(self, [
            ("nif", "NIF", 120), ("nome", "Nome", 260),
            ("email", "E-mail", 260), ("telefone", "Telefone", 120),
        ])

    def atualizar_lista(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        if not self.user.lst_user:
            self.tree.insert("", "end", values=("—", "Nenhum utilizador encontrado.", "—", "—"))
            return
        for u in self.user.lst_user:
            self.tree.insert("", "end", values=(u.nif, u.nome, u.email, u.telefone))

    def _linha_selecionada(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Aviso", "Selecione um utilizador na lista.")
            return None
        nif = self.tree.item(sel[0], "values")[0]
        for u in self.user.lst_user:
            if u.nif == nif:
                return u
        return None

    def abrir_novo(self):
        def confirmar(valores):
            nif = valores["nif"]
            if not validar_nif(nif):
                messagebox.showerror("NIF inválido", "O NIF deve conter apenas números e ter 9 dígitos!")
                return False
            for elem in self.user.lst_user:
                if elem.nif == nif:
                    messagebox.showerror("Erro", f"Utilizador com NIF {nif} já existe!")
                    return False

            nome = valores["nome"].title()
            if not nome:
                messagebox.showerror("Erro", "O nome é obrigatório.")
                return False

            email = valores["email"]
            if not validar_email(email):
                messagebox.showerror("E-mail inválido", "O email é inválido!")
                return False

            telefone = valores["telefone"]
            if not validar_telefone(telefone):
                messagebox.showerror("Telefone inválido", "O Telefone deve conter apenas números e ter 9 dígitos!")
                return False

            novo_user = User(nif, nome, email, telefone)
            self.user.lst_user.append(novo_user)
            self.user.salvarCSV()
            messagebox.showinfo("Sucesso", f"Utilizador «{nome} - {nif}» adicionado com sucesso!")
            self.atualizar_lista()
            return True

        abrir_formulario(self, "Novo Utilizador", [
            ("NIF (9 dígitos):", "nif", ""),
            ("Nome:", "nome", ""),
            ("E-mail:", "email", ""),
            ("Telefone (9 dígitos):", "telefone", ""),
        ], confirmar)

    def remover(self):
        utilizador = self._linha_selecionada()
        if not utilizador:
            return
        if messagebox.askyesno("Confirmar remoção",
                                f"Tem certeza que deseja excluir o Utilizador «{utilizador.nome}»?"):
            self.user.lst_user.remove(utilizador)
            self.user.salvarCSV()
            messagebox.showinfo("Sucesso", "Utilizador removido com sucesso!")
            self.atualizar_lista()


############################
# EMPRÉSTIMOS
############################
class FrameEmprestimos(tk.Frame):
    def __init__(self, parent, gestao_emprestimo: GestaoEmprestimo, acervo: Acervo, gestao_user: GestaoUser):
        super().__init__(parent, bg=COR_FUNDO)
        self.emprestimo = gestao_emprestimo
        self.acervo = acervo
        self.user = gestao_user
        self._criar_widgets()

    def _criar_widgets(self):
        cabecalho(self, "Empréstimos")

        acoes = tk.Frame(self, bg=COR_FUNDO)
        acoes.pack(fill="x", padx=30, pady=(0, 10))
        criar_botao(acoes, "+ Novo Empréstimo", COR_SUCESSO, self.abrir_novo).pack(side="left")
        criar_botao(acoes, "Devolver Livro", COR_PRIMARIA, self.devolver).pack(side="left", padx=8)

        self.tree = criar_tabela(self, [
            ("id", "ID", 55), ("isbn", "ISBN", 130), ("nif", "NIF Utilizador", 110),
            ("qnt", "Qtd.", 60), ("data_req", "Data Requisição", 130),
            ("data_dev", "Devolução Prevista", 150), ("ativo", "Ativo", 70),
        ])

    def atualizar_lista(self):
        for linha in self.tree.get_children():
            self.tree.delete(linha)
        if not self.emprestimo.lst_emprestimo:
            self.tree.insert("", "end", values=("—", "Nenhum empréstimo registado.", "—", "—", "—", "—", "—"))
            return
        for e in self.emprestimo.lst_emprestimo:
            self.tree.insert("", "end", values=(
                e.contId, e.isbn, e.nif, e.qnt_emprestado,
                e.data_requisicao.strftime("%d/%m/%Y"),
                e.data_dev_prevista.strftime("%d/%m/%Y"),
                "Sim" if e.emprestado else "Não",
            ))

    def abrir_novo(self):
        def confirmar(valores):
            isbn = valores["isbn"].replace("-", "")
            if not validar_isbn(isbn):
                messagebox.showerror("ISBN inválido", "ISBN inválido! O ISBN deve conter apenas 13 números!")
                return False

            livro_encontrado = None
            for livro in self.acervo.lst_livro:
                if livro.isbn == isbn:
                    livro_encontrado = livro
                    break
            if not livro_encontrado:
                messagebox.showerror("Erro", f"O livro com o ISBN {isbn} não existe no acervo!")
                return False
            if livro_encontrado.qnt < 1:
                messagebox.showerror("Erro", f"Não há exemplares disponíveis do livro '{livro_encontrado.titulo}'.")
                return False

            nif = valores["nif"]
            if not validar_nif(nif):
                messagebox.showerror("NIF inválido", "O NIF deve conter apenas números e ter 9 dígitos!")
                return False
            if not any(elem.nif == nif for elem in self.user.lst_user):
                messagebox.showerror("Erro", "Utilizador não existe, deve registá-lo primeiro!")
                return False

            try:
                qnt_emprestado = int(valores["qnt"])
            except ValueError:
                messagebox.showerror("Erro", "Digite um número inteiro válido para a quantidade.")
                return False
            if qnt_emprestado <= 0:
                messagebox.showerror("Erro", "A quantidade emprestada deve ser maior que zero.")
                return False
            if qnt_emprestado > livro_encontrado.qnt:
                messagebox.showerror("Erro", f"Só existem {livro_encontrado.qnt} exemplares disponíveis.")
                return False

            data_atual = datetime.now().date()
            try:
                data_requisicao = datetime.strptime(valores["data_req"], "%d/%m/%Y").date()
            except ValueError:
                messagebox.showerror("Erro", "Formato de data inválido! Use DD/MM/AAAA (ex: 25/12/2026).")
                return False
            if data_requisicao < data_atual:
                messagebox.showerror("Erro", "Não pode introduzir uma data passada!")
                return False

            try:
                data_dev_prevista = datetime.strptime(valores["data_dev"], "%d/%m/%Y").date()
            except ValueError:
                messagebox.showerror("Erro", "Formato de data inválido! Use o formato DD/MM/AAAA (ex: 25/12/2026).")
                return False
            if data_dev_prevista <= data_atual:
                messagebox.showerror("Erro", "A data de devolução deve ser posterior à Data de requisição!")
                return False

            livro_encontrado.qnt -= qnt_emprestado
            novo_emprestimo = EmprestimoLivro(self.emprestimo.contId, isbn, qnt_emprestado, nif,
                                               data_requisicao, data_dev_prevista, emprestado=True)
            self.emprestimo.lst_emprestimo.append(novo_emprestimo)
            self.emprestimo.contId += 1
            self.emprestimo.salvarCSV()
            self.acervo.salvarCSV()
            messagebox.showinfo("Sucesso", f"Novo empréstimo «{novo_emprestimo.contId}» registado com sucesso!")
            self.atualizar_lista()
            return True

        hoje = datetime.now().strftime("%d/%m/%Y")
        abrir_formulario(self, "Novo Empréstimo", [
            ("ISBN do Livro:", "isbn", ""),
            ("NIF do Utilizador:", "nif", ""),
            ("Quantidade Emprestada:", "qnt", "1"),
            ("Data de Requisição (DD/MM/AAAA):", "data_req", hoje),
            ("Data de Devolução Prevista (DD/MM/AAAA):", "data_dev", ""),
        ], confirmar)

    def devolver(self):
        isbn_pre = ""
        sel = self.tree.selection()
        if sel:
            valores = self.tree.item(sel[0], "values")
            if len(valores) > 1:
                isbn_pre = valores[1]

        def confirmar(valores):
            isbn = valores["isbn"].replace("-", "")
            if not validar_isbn(isbn):
                messagebox.showerror("ISBN inválido", "ISBN inválido! O ISBN deve conter apenas 13 números!")
                return False

            for elem in self.emprestimo.lst_emprestimo:
                if elem.isbn == isbn and elem.emprestado:
                    if not messagebox.askyesno("Confirmar devolução",
                                                "Tem certeza que deseja devolver o livro?"):
                        return False
                    for livro in self.acervo.lst_livro:
                        if livro.isbn == isbn:
                            livro.qnt += elem.qnt_emprestado
                            break
                    self.emprestimo.lst_emprestimo.remove(elem)
                    self.emprestimo.salvarCSV()
                    self.acervo.salvarCSV()
                    messagebox.showinfo("Sucesso", "Livro devolvido!")
                    self.atualizar_lista()
                    return True

            messagebox.showwarning("Aviso", f"Livro com o ISBN {isbn} não está emprestado!")
            return False

        abrir_formulario(self, "Devolver Livro", [
            ("ISBN do Livro:", "isbn", isbn_pre),
        ], confirmar)


############################
# JANELA PRINCIPAL
############################
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Sistema de Gestão de Biblioteca")
        self.geometry("1150x680")
        self.minsize(980, 600)
        self.configure(bg=COR_FUNDO)

        # Instâncias das classes ClassesBiblioteca.py
        self.acervo = Acervo()
        self.user = GestaoUser()
        self.emprestimo = GestaoEmprestimo()

        self._configurar_estilo()
        self._criar_layout()
        self.mostrar_acervo()

    def _configurar_estilo(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("Treeview", background=COR_CARD, fieldbackground=COR_CARD,
                         foreground=COR_TEXTO, rowheight=28, font=FONTE_NORMAL, borderwidth=0)
        style.configure("Treeview.Heading", background="#eef1f6", foreground=COR_TEXTO,
                         font=FONTE_SUBTITULO, relief="flat", padding=(8, 8))
        style.map("Treeview", background=[("selected", COR_PRIMARIA)],
                  foreground=[("selected", "white")])
        style.configure("TCombobox", font=FONTE_NORMAL)

    def _criar_layout(self):
        sidebar = tk.Frame(self, bg=COR_SIDEBAR, width=220)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="Biblioteca", bg=COR_SIDEBAR, fg="white",
                 font=("Segoe UI", 15, "bold")).pack(pady=(32, 36), padx=22, anchor="w")

        self._botoes_sidebar = {}
        self._botao_sidebar(sidebar, "acervo", "Acervo", self.mostrar_acervo)
        self._botao_sidebar(sidebar, "emprestimos", "Empréstimos", self.mostrar_emprestimos)
        self._botao_sidebar(sidebar, "utilizadores", "Utilizadores", self.mostrar_utilizadores)

        tk.Frame(sidebar, bg=COR_SIDEBAR).pack(expand=True, fill="both")
        tk.Label(sidebar, text="Gestão de Biblioteca v1.0", bg=COR_SIDEBAR,
                 fg=COR_TEXTO_CLARO, font=("Segoe UI", 8)).pack(pady=14)

        self.container = tk.Frame(self, bg=COR_FUNDO)
        self.container.pack(side="right", fill="both", expand=True)

        self.frame_acervo = FrameAcervo(self.container, self.acervo)
        self.frame_emprestimos = FrameEmprestimos(self.container, self.emprestimo, self.acervo, self.user)
        self.frame_utilizadores = FrameUtilizadores(self.container, self.user)

        for f in (self.frame_acervo, self.frame_emprestimos, self.frame_utilizadores):
            f.place(relx=0, rely=0, relwidth=1, relheight=1)

    def _botao_sidebar(self, parent, chave, texto, comando):
        btn = tk.Button(parent, text=texto, command=comando, bg=COR_SIDEBAR, fg="white",
                        activebackground=COR_SIDEBAR_HOVER, activeforeground="white",
                        bd=0, anchor="w", font=FONTE_SUBTITULO, padx=22, pady=13, cursor="hand2")
        btn.pack(fill="x")
        btn.bind("<Enter>", lambda e: btn.config(bg=COR_SIDEBAR_HOVER)
                 if btn["bg"] != COR_SIDEBAR_ATIVO else None)
        btn.bind("<Leave>", lambda e: btn.config(bg=COR_SIDEBAR)
                 if btn["bg"] != COR_SIDEBAR_ATIVO else None)
        self._botoes_sidebar[chave] = btn

    def _marcar_ativo(self, chave):
        for k, btn in self._botoes_sidebar.items():
            btn.config(bg=COR_SIDEBAR_ATIVO if k == chave else COR_SIDEBAR)

    def mostrar_acervo(self):
        self.frame_acervo.tkraise()
        self.frame_acervo.atualizar_lista()
        self._marcar_ativo("acervo")

    def mostrar_emprestimos(self):
        self.frame_emprestimos.tkraise()
        self.frame_emprestimos.atualizar_lista()
        self._marcar_ativo("emprestimos")

    def mostrar_utilizadores(self):
        self.frame_utilizadores.tkraise()
        self.frame_utilizadores.atualizar_lista()
        self._marcar_ativo("utilizadores")



if __name__ == "__main__":
    App().mainloop()