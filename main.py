from usuarios.main import UsuarioService

if __name__ == '__main__':
    print("Bem vindo!")
    print("="*60)

    while True:
        print()
        print("Escolha uma opção")
        print("[1] Criar uma conta")
        print("[0] Sair")
        try:
            opcao = int(input())
        except ValueError:
            print("Apenas numeros")
            continue
        match opcao:
            case 1:
                UsuarioService.criar_usuario()
            case 0:
                break
            case _:
                print("Opção inválida!")