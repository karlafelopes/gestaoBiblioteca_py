from ClassesBiblioteca import *
def main():
    acervo = Acervo()
    user = GestaoUser()
    emprestimo = GestaoEmprestimo()
    ##MENU PRINCIPAL:
    while True:
        print("##MENU PRINCIPAL##")
        print("1) Acervo")
        print("2) Empréstimos")
        print("3) Utilizadores")
        print("0) Sair")

        op = input("Digite a opção desejada: ")
        match op:
            case "1":
                print("# ACERVO #")
                print("a) Listar livro")
                print("b) Procurar livro")
                print("c) Registar livro")
                print("d) Atualizar livro")
                print("e) Remover livro")
                print("0) Voltar")
                op_cad = input("Digite a opção desejada: ").lower().strip()

                match op_cad:
                    case "a":
                        acervo.listarLivro()
                    case "b":
                        acervo.procurarLivro()
                    case "c":
                        acervo.registoLivro()
                    case "d":
                        acervo.atualizarLivro()
                    case "e":
                        acervo.removerLivro()
                    case "0":
                        break

            case "2":
                print("# EMPRÉSTIMOS #")
                print("a) Listar Empréstimos")
                print("b) Registar Empréstimo")
                print("c) Devolução")
                print("0) Voltar")
                op_emp = input("Digite a opção desejada: ").lower().strip()

                match op_emp:
                    case "a":
                        emprestimo.listarEmpresimo()
                    case "b":
                        emprestimo.registoEmprestimo(acervo, user)
                    case "c":
                        emprestimo.devolverLivro(acervo)
                    case "0":
                        break
            case "3":
                print("# UTILIZADOR #")
                print("a) Listar Usuário")
                print("b) Registar Usuário")
                print("c) Remover Usuário")
                print("0) Voltar")
                op_uti = input("Digite a opção desejada: ").lower().strip()

                match op_uti:
                    case "a":
                        user.listarUser()
                    case "b":
                        user.registoUser()
                    case "c":
                        user.excluirUser()
                    case "0":
                        break

            case "0":
                print("Volte sempre!")
                break
            case other:
                print("Opção inválida")

        input("<<ENTER>> para continuar...")

if __name__ == "__main__":
    main()
