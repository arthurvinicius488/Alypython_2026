logado = False
usuario_logado = ""
usuarios = [{"nome": "Administrador", "login": "admin", "senha": "123"}]

while True:
    print("\033c", end="")
    print("#############################################")
    print("SISTEMA DE CADASTRO DE USUÁRIOS")
    print("#############################################\n")

    if not logado:
        print("=== LOGIN ===")
        login = input("Digite seu login: ").strip().lower()
        senha = input("Digite sua senha: ").strip()

        usuario_encontrado = None
        for u in usuarios:
            if u["login"] == login:
                usuario_encontrado = u

        if usuario_encontrado and usuario_encontrado["senha"] == senha:
            print(f"\nLogin realizado com sucesso! Bem-vindo, {usuario_encontrado['nome']}!\n")
            input("ENTER para continuar...")
            logado = True
            usuario_logado = login
        else:
            input("\nLogin ou senha inválidos! ENTER para tentar novamente.")

    else:
        print("=== MENU PRINCIPAL ===")
        print(f"Usuário logado: {usuario_logado}")
        print("1 - Inserir usuário\n2 - Pesquisar usuário\n3 - Remover usuário")
        print("4 - Listar todos os usuários\n5 - Logout\n6 - Encerrar")

        opcao = input("Escolha uma opção: ").strip()
        print("\033c", end="")

        if opcao == "1":
            print("=== INSERIR USUÁRIO ===")
            nome = input("Digite o nome: ").strip()
            login = input("Digite o login: ").strip().lower()
            senha = input("Digite a senha (mínimo 4 dígitos): ").strip()

            login_existe = False
            for u in usuarios:
                if u["login"] == login:
                    login_existe = True

            if not nome:
                print("\nErro: o nome não pode ser vazio!")
            elif not login:
                print("\nErro: o login não pode ser vazio!")
            elif " " in login:
                print("\nErro: o login não pode conter espaços!")
            elif login_existe:
                print("\nErro: já existe um usuário com esse login!")
            elif len(senha) < 4:
                print("\nErro: a senha deve ter no mínimo 4 dígitos!")
            else:
                usuarios += [{"nome": nome, "login": login, "senha": senha}]
                print("\nUsuário cadastrado!")

            input("\nENTER para continuar...")

        elif opcao == "2":
            print("=== PESQUISAR USUÁRIO ===")
            login = input("Digite o login para pesquisar: ").strip().lower()

            usuario_encontrado = None
            for u in usuarios:
                if u["login"] == login:
                    usuario_encontrado = u

            if not login:
                print("\nErro: o login não pode ser vazio!")
            elif usuario_encontrado:
                print(f"\nUsuário encontrado!\nLogin: {usuario_encontrado['login']} | Nome: {usuario_encontrado['nome']}")
            else:
                print("\nUsuário não encontrado!")

            input("\nENTER para continuar...")

        elif opcao == "3":
            print("=== REMOVER USUÁRIO ===")
            login = input("Digite o login para remover: ").strip().lower()

            login_existe = False
            for u in usuarios:
                if u["login"] == login:
                    login_existe = True

            if not login:
                print("\nErro: o login não pode ser vazio!")
            elif login == "admin":
                print("\nErro: não é permitido remover o usuário administrador!")
            elif login == usuario_logado:
                print("\nErro: você não pode remover o usuário que está logado!")
            elif not login_existe:
                print("\nUsuário não encontrado!")
            else:
                nova_lista = []
                for u in usuarios:
                    if u["login"] != login:
                        nova_lista += [u]
                usuarios = nova_lista
                print("\nUsuário removido!")

            input("\nENTER para continuar...")

        elif opcao == "4":
            print("=== LISTA DE USUÁRIOS ===")
            if not usuarios:
                print("Nenhum usuário cadastrado.")
            else:
                for u in usuarios:
                    print(f"Login: {u['login']} | Nome: {u['nome']}")

            input("\nENTER para continuar...")

        elif opcao == "5":
            print("Fazendo logout...")
            input("ENTER para voltar para o login.")
            usuario_logado = ""
            logado = False

        elif opcao == "6":
            print("Encerrando o sistema... Até logo!")
            break

        else:
            input("Opção inválida! ENTER para continuar...")