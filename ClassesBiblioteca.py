import csv
import os
from datetime import datetime

def validar_isbn(isbn):
    if not isbn:
        return  False
    if len(isbn) == 13 and isbn.isdigit():
        return True
    print("ISBN inválido! O ISBN deve conter apenas 13 números!")
    return False


def validar_nif(nif):
    if not nif:
        return  False
    if len(nif) == 9 and nif.isdigit():
        return True
    print("O NIF deve conter apenas números e ter 9 dígitos!")
    return False


def validar_telefone(tel):
    if not tel:
        return  False
    if len(tel) == 9 and tel.isdigit():
        return True
    print("O Telefone deve conter apenas números e ter 9 dígitos!")
    return False


def validar_email(email):
    if "@" in email and "." in email:
        return True
    else:
        print("O email é inválido!")
        return False

###############################################
###USER
###UTILIZADORES, nif é identificador único
class User:
    def __init__(self, nif, nome, email, telefone):
        self.nif = nif
        self.nome = nome
        self.email = email
        self.telefone = telefone

    def __str__(self):
        return (f"------\nNIF: {self.nif}\n"
                f"Nome: {self.nome}\n"
                f"E-mail: {self.email}\n"
                f"Telefone: {self.telefone}\n")


class GestaoUser:
    ficheiro_csv = "usuarios.csv"

    def __init__(self):
        self.lst_user = []
        self.carregarCSV()

    def salvarCSV(self):
        with open(self.ficheiro_csv, "w", newline="", encoding="utf-8") as fp:
            escritor = csv.DictWriter(fp, fieldnames=["nif", "nome", "email", "telefone"])
            for user in self.lst_user:
                escritor.writerow({"nif":user.nif, "nome":user.nome, "email":user.email, "telefone":user.telefone})


    def carregarCSV(self):
        self.lst_user = []
        if not os.path.exists(self.ficheiro_csv):
            return
        with open(self.ficheiro_csv, "r", newline="", encoding="utf-8") as fp:
            dados_user = csv.DictReader(fp, fieldnames=["nif", "nome", "email", "telefone"])
            for elem in dados_user:
                self.lst_user.append(User(elem["nif"], elem["nome"], elem["email"], elem["telefone"], ))


    def listarUser(self):
        if not self.lst_user:
            print("Nenhum utilizador encontrado.")
            return
        for user in self.lst_user:
            print(user)

    def registoUser(self):
        while True:
            nif = input("NIF do utilizador: ").strip()
            #while not nif.isdigit() or len(nif) != 9 or nif is None: #virou função
            while not validar_nif(nif):
                #print("O NIF deve conter apenas números e ter 9 dígitos!")
                nif = input("NIF do utilizador: ").strip()
            user_registado = False
            for elem in self.lst_user:
                if elem.nif == nif:
                    print(f"Utilizador com NIF {nif} já existe!")
                    print(elem)
                    user_registado = True
                    return
            if user_registado:
                resp = input("Deseja registar outro Utilizador (y/n)?").strip().lower()
                if resp == "y":
                    continue
                else:
                    break

            nome = input("Nome: ").strip().title()
            email = input("E-mail: ").strip()
            while not validar_email(email):
                email = input("E-mail: ").strip()
            telefone = input("Telefone do utilizador: ").strip()
            while not validar_telefone(telefone):
            #while not telefone.isdigit() or len(telefone) != 9 or telefone is None:
                #print("O Telefone deve conter apenas números e ter 9 dígitos!")
                telefone = input("Telefone do utilizador: ").strip()
            novo_user = User(nif, nome, email, telefone)
            self.lst_user.append(novo_user)
            self.salvarCSV()
            print(f"Utilizador <<{nome} - {nif}>> adicionado com sucesso!")
            print(novo_user)
            resp = input("Deseja registar outro utilizador (y/n)?").strip().lower()
            if resp != "y":
                break


    def excluirUser(self):
        while True:
            nif = input("Digite o NIF do utilizador que deseja remover: ").strip()
            while not validar_nif(nif):
                nif = input("Digite o NIF do utilizador que deseja remover: ").strip()
            encontrado = False
            for elem in self.lst_user:
                if elem.nif == nif:
                    encontrado = True
                    resp = input("Tem certeza que deseja excluir o Utilizador (y/n)? ").lower().strip()
                    if resp == "y":
                        self.lst_user.remove(elem)
                        self.salvarCSV()
                        print("Utilizador removido com sucesso!")
                    break
            if not encontrado:
                print(f"Utilizador com o NIF {nif} não existe!")
            resp = input("Deseja excluir outro Utilizador?").strip().lower()
            if resp != "y":
                break

#############################################
###LIVRO - ACERVO
#############################################
#cadastro de livros no acervo da biblioteca, o isbn é identificador único
class Livro:
    def __init__(self, isbn, titulo, autor, qnt): #isbn de 10 a 13 dígitos
        self.isbn = isbn
        self.titulo = titulo
        self.autor = autor
        self.qnt = int(qnt) #quantidade de livros no acervo


    def __str__(self):
        return (f"------\nISBN: {self.isbn}\n"                
                f"Título: {self.titulo}\n"
                f"Autor: {self.autor}\n"
                f"Quantidade de Exemplares: {self.qnt}")

class Acervo: #cadastro,
    ficheiro_csv = "livros.csv"

    def __init__(self):
        self.lst_livro = []
        self.carregarCSV()

    def salvarCSV(self):
        with open(self.ficheiro_csv, "w", newline="", encoding="utf-8") as fp:
            escritor = csv.DictWriter(fp, fieldnames=["isbn", "titulo", "autor", "qnt"])
            for livro in self.lst_livro:
                escritor.writerow({"isbn":livro.isbn, "titulo":livro.titulo, "autor":livro.autor, "qnt":livro.qnt})


    def carregarCSV(self):
        self.lst_livro = []
        if not os.path.exists(self.ficheiro_csv):
            return
        with open(self.ficheiro_csv, "r", newline="", encoding="utf-8") as fp:
            dados_livro = csv.DictReader(fp, fieldnames=["isbn", "titulo", "autor", "qnt"])
            for elem in dados_livro:
                self.lst_livro.append(Livro(elem["isbn"], elem["titulo"], elem["autor"], elem["qnt"]))


    def listarLivro(self):
        if not self.lst_livro:
            print("Nenhum livro no acervo.")
            return
        for livro in self.lst_livro:
            print(livro)


    def registoLivro(self):
        while True:
            isbn = input("ISBN: ").strip().replace("-", "")
            #while not isbn.isdigit() or len(isbn) != 13 or isbn is None: #virou funçao
                #print("ISBN inválido! ISBN deve conter apenas 13 números!")
            while not validar_isbn(isbn):
                isbn = input("ISBN do livro: ").strip().replace("-", "")
            titulo = input("Título do Livro: ").strip().title()
            autor = input("Autor(a) do Livro: ").strip().title()

            livro_acervo= None
            for elem in self.lst_livro:
                if elem.isbn == isbn:
                    livro_acervo = elem
                    break
            if livro_acervo:
                if livro_acervo.titulo == titulo and livro_acervo.autor == autor:
                    livro_acervo.qnt += 1
                    print(f"Livro com o ISBN {isbn} já existe. Mais um exemplar adicionado!")
                    #print(livro_acervo)
                    self.salvarCSV()
                else:
                    print(F"Título/Autor não coincidem com o registo do ISBN {isbn}")
            else:
                novo_livro = Livro(isbn, titulo, autor, 1)
                self.lst_livro.append(novo_livro)
                self.salvarCSV()
                print("Livro adicionado com sucesso!")
                print(novo_livro)
            resp = input("Deseja registar outro Livro (s/n)?").strip().lower()
            if resp != "s":
                break

##funçao para procurar livro por titulo, autor ou isbn##
    def procurarLivro(self):
        while True:
            print("\n\nEscolha uma opção: ")
            print(f"a) Procurar por Título")
            print(f"b) Procurar por Autor(a)")
            print(f"c) Procurar por ISBN")
            print(f"x) Retroceder...")
            op = input("Qual a opção? ").strip().lower()
            if op == "a":
                titulo = input("Título do livro: ").strip().title()
                for elem in self.lst_livro:
                    if elem.titulo == titulo:
                        return elem
                print(f"O livro '{titulo}' não foi encontrado!")
                return None

            elif op == "b":
                autor = input("Autor(a) do livro: ").strip().title()
                for elem in self.lst_livro:
                    if elem.autor == autor:
                        return elem
                print(f"Nenhum livro com o '{autor}' foi encontrado!")
                return None

            elif op == "c":
                isbn = input("ISBN do livro: ").strip().replace("-", "")
                while not validar_isbn(isbn):
                    isbn = input("ISBN do livro: ").strip().replace("-", "")
                for elem in self.lst_livro:
                    if elem.isbn == isbn:
                        return elem
                print(f"O livro com o '{isbn}' não foi encontrado!")
                return None
            elif op == "x":
                print("Voltando ao menu anterior...")
                return None
            else:
                print("Opção inválida!")
            input("<<ENTER>> para continuar...")


    def removerLivro(self):
        while True:
            isbn = input("Digite o ISBN do livro a remover: ").strip().replace("-","")
            while not validar_isbn(isbn):
                isbn = input("ISBN do livro: ").strip().replace("-", "")
            livro_encontrado = False
            for elem in self.lst_livro:
                if elem.isbn == isbn:
                    if elem.isbn == isbn:
                        livro_encontrado = True
                        resp = input("Tem certeza que deseja remover o livro (y/n)? ").lower().strip()
                        if resp == "y":
                            self.lst_livro.remove(elem)  # remove remove o objeto da lista,
                            self.salvarCSV()
                            print("Livro removido com sucesso!")
                        break
            if not livro_encontrado:
                print(f"Livro com o ISBN {isbn} não existe no acervo!")
            resp = input("Deseja remover outro Livro?").strip().lower()
            if resp != "y":
                break


    def atualizarLivro(self):
        while True:
            livro_encontrado = self.procurarLivro()

            if livro_encontrado:
                while True:
                    print(f"\nLivro encontrado: {livro_encontrado.__dict__}")
                    print("\n\nEscolha uma opção para editar: ")
                    print(f"a) ISBN: {livro_encontrado.isbn}")
                    print(f"b) Título: {livro_encontrado.titulo}")
                    print(f"c) Autor(a): {livro_encontrado.autor}")
                    print(f"d) Quantidade de Exemplares: {livro_encontrado.qnt}")
                    print(f"x) Retroceder...")
                    op = input("Qual a opção? ").strip().lower()
                    if op == "a":
                        nvIsbn = input("Novo ISBN: ").strip().title()
                        while not validar_isbn(nvIsbn):
                            nvIsbn = input("Novo ISBN: ").strip().title()
                        livro_encontrado.isbn = nvIsbn
                        self.salvarCSV()
                        print(f"ISBN «{nvIsbn}» atualizado com sucesso!")
                    elif op == "b":
                        nvTitulo = input("Título do Livro: ").strip().title()
                        livro_encontrado.titulo = nvTitulo
                        self.salvarCSV()
                        print(f"Título «{nvTitulo}» atualizado com sucesso!")
                    elif op == "c":
                        nvAutor = input("Autor(a) do Livro: ").strip().title()
                        livro_encontrado.autor = nvAutor
                        self.salvarCSV()
                        print(f"Autor(a) «{nvAutor}» atualizado com sucesso!")
                    elif op == "d":
                        try:
                            nvQnt= int(input("Quantidade de Exemplares: "))
                            livro_encontrado.qnt = nvQnt
                            self.salvarCSV()
                            print(f"Quantidade «{nvQnt}» atualizado com sucesso!")
                        except ValueError:
                            print("Digite um número inteiro válido para a quantidade.")
                    elif op == "x":
                        print("Menu anterior...")
                        return
                    else:
                        print("Opção inválida")
            else:
                print("Livro não encontrado.")
            resp = input("Deseja atualizar outro Livro?").strip().lower()
            if resp == "y":
                self.atualizarLivro()
            else:
                return

#########################################################
####EMPRESTIMO
#########################################################

class EmprestimoLivro:
    def __init__(self, contId, isbn, qnt_emprestado, nif, data_requisicao, data_dev_prevista, emprestado):
        self.contId = contId
        self.isbn = isbn
        self.qnt_emprestado = qnt_emprestado
        self.nif = nif
        self.data_requisicao = data_requisicao
        self.data_dev_prevista = data_dev_prevista
        self.emprestado = emprestado

    def __str__(self):
        return (f"------\nID do Empréstimo: {self.contId}\n"
                f"ISBN: {self.isbn}\n"
                f"NIF Utilizador: {self.nif}\n"
                f"Quantidade Emprestada: {self.qnt_emprestado}\n"
                f"Data Requisição: {self.data_requisicao.strftime('%d/%m/%Y')}\n"
                f"Data Devolução Prevista: {self.data_dev_prevista.strftime('%d/%m/%Y')}\n"
                f"Ativo: {self.emprestado}")


class GestaoEmprestimo:
    ficheiro_csv = "emprestimo.csv"

    def __init__(self):
        self.lst_emprestimo = []
        self.contId = 1
        self.carregarCSV()

    def salvarCSV(self):
        with open(self.ficheiro_csv, "w", newline="", encoding="utf-8") as fp:
            escritor = csv.DictWriter(fp, fieldnames=["contId", "isbn", "qnt_emprestado", "nif",
                                                      "data_requisicao", "data_dev_prevista", "emprestado"])
            for emp in self.lst_emprestimo:
                escritor.writerow({"contId": emp.contId,"isbn": emp.isbn,"qnt_emprestado": emp.qnt_emprestado,
                                   "nif": emp.nif,"data_requisicao": emp.data_requisicao.strftime("%d/%m/%Y"),
                                    "data_dev_prevista": emp.data_dev_prevista.strftime("%d/%m/%Y"),
                                    "emprestado": emp.emprestado})


    def carregarCSV(self):
        self.lst_emprestimo = []
        if not os.path.exists(self.ficheiro_csv):
            return
        maior_id = 0
        with open(self.ficheiro_csv, "r", newline="", encoding="utf-8") as fp:
            dados_emp = csv.DictReader(fp, fieldnames=["contId", "isbn", "qnt_emprestado", "nif",
                                                      "data_requisicao", "data_dev_prevista", "emprestado"])
            for elem in dados_emp:
                contId = int(elem["contId"])
                self.lst_emprestimo.append(EmprestimoLivro(contId, elem["isbn"], int(elem["qnt_emprestado"]), elem["nif"],
                                                           datetime.strptime(elem["data_requisicao"], "%d/%m/%Y").date(),
                                                           datetime.strptime(elem["data_dev_prevista"], "%d/%m/%Y").date(),
                                                           elem["emprestado"] == "True"))
                maior_id = max(maior_id, contId)
            self.contId += maior_id

    def listarEmpresimo(self):
        if not self.lst_emprestimo:
            print("Nenhum empréstimo registado.")
            return
        for livro in self.lst_emprestimo:
            print(livro)

    def registoEmprestimo(self, acervo, user): #acervo e user como parâmetros para a função
        print("\n>>> REGISTAR NOVO EMPRÉSTIMO <<<")

############# validar livro
        isbn = input("ISBN do livro: ").strip().replace("-", "")
        while not validar_isbn(isbn):
            isbn = input("ISBN do livro: ").strip().replace("-", "")
        livro_encontrado = None
        for livro in acervo.lst_livro:
            if livro.isbn == isbn:
                livro_encontrado = livro
                break
        if not livro_encontrado:
            print(f"Erro: O livro com o ISBN {isbn} não existe no acervo!")
            return
        if livro_encontrado.qnt < 1:
            print(f"Não há exemplares disponíveis do livro '{livro_encontrado.titulo}'.")
            return

############### validar utilizador
        nif = input("NIF do utilizador: ").strip()
        while not validar_nif(nif):
            nif = input("NIF do utilizador: ").strip()
        encontrado = False  # muda de estado se encontrar um telefone retendido
        for elem in user.lst_user:
            if elem.nif == nif:  # encontrou um user, não serve
                encontrado = True  # ativa o estado de True, pois encontrou um igual ao que quer registar
                break  # se encontrou não vale a pena continuar a procurar
        if not encontrado:
            print("Utilizador não existe, deve registá-lo primeiro!")
            return

        qnt_emprestado = int(input("Quantidade Emprestada: "))
        if qnt_emprestado > livro_encontrado.qnt:
            print(f"Erro: Só existem {livro_encontrado.qnt} exemplares disponíveis.")
            return
################ validar datas
        data_atual = datetime.now().date()
        while True:
            data_requisicao = input("Data de Requisicao (DD/MM/AAAA): ").strip()
            try:
                data_requisicao = datetime.strptime(data_requisicao, "%d/%m/%Y").date()
                if data_requisicao < data_atual:
                    print("Erro: Não pode introduzir uma data passada!")
                    return
                break
            except ValueError:
                print("Erro: Formato de data inválido! Use DD/MM/AAAA (ex: 25/12/2026).")

        while True:
            data_dev_prevista = input("Data de Devolução Prevista (DD/MM/AAAA): ").strip()
            try:
                data_dev_prevista = datetime.strptime(data_dev_prevista, "%d/%m/%Y").date()
                if data_dev_prevista <= data_atual:
                    print("Erro: A data de devolução deve ser posterior à Data de requisição!")
                    return
                break
            except ValueError:
                print("Erro: Formato de data inválido! Use o formato DD/MM/AAAA (ex: 25/12/2026).")


        livro_encontrado.qnt -= qnt_emprestado
        novoEmprestimo = (EmprestimoLivro(self.contId, isbn, qnt_emprestado, nif, data_requisicao, data_dev_prevista,
                                   emprestado=True))
        self.lst_emprestimo.append(novoEmprestimo)
        self.contId += 1
        self.salvarCSV()
        acervo.salvarCSV()
        print(f"\nNovo empréstimo <<{novoEmprestimo.contId}>>registado com sucesso!")
        resp = input("Deseja registar outro Empréstimo?").strip().lower()
        if resp == "y":
            self.registoEmprestimo(acervo, user)
        else:
            return


    def devolverLivro(self, acervo):
        isbn = input("Qual o ISBN do livro a devolver? ").strip().replace("-", "")
        while not validar_isbn(isbn):
            isbn = input("Qual o ISBN do livro a devolver? ").strip().replace("-", "")
        for elem in self.lst_emprestimo:
            if elem.isbn == isbn and elem.emprestado:
                resp= input("Tem certeza que deseja devolver o livro (y/n)? ").lower().strip()
                if resp == "y":
                    for livro in acervo.lst_livro:
                        if livro.isbn == isbn:
                            livro.qnt += elem.qnt_emprestado
                            break
                    self.lst_emprestimo.remove(elem)# remove remove o objeto da lista de emprestimos
                    self.salvarCSV()
                    acervo.salvarCSV()
                    print("Livro devolvido!")
                return
        print(f"Livro com o ISBN {isbn} não está emprestado!")
        resp = input("Deseja devolver outro Livro?").strip().lower()
        if resp == "y":
            self.devolverLivro(acervo)
        else:
            return


