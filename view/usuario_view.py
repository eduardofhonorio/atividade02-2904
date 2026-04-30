class UsuarioView:

    def mostrar_menu(self):
        print("\n" + "="*30)
        print(f"{' MENU PRINCIPAL ':^30}")
        print("="*30)
        print(" [1] Cadastrar Usuário")
        print(" [2] Listar Usuários")
        print(" [0] Sair")
        print("-" * 30)

    def obter_dados_usuario(self):
        print("\n--- Novo Cadastro ---")
        nome = input(" > Nome:  ").strip()
        email = input(" > Email: ").strip()
        return nome, email

    def mostrar_usuarios(self, usuarios):
        print("\n" + "ID".ljust(5) + "| " + "NOME".ljust(20) + "| " + "EMAIL")
        print("-" * 50)
        if not usuarios:
            print("Nenhum usuário cadastrado.")
        else:
            for u in usuarios:
                print(f"{str(u.id).ljust(5)}| {u.nome.ljust(20)}| {u.email}")
        print("-" * 50)

    def mostrar_mensagem(self, mensagem):
        print(f"\n>>> {mensagem} <<<")