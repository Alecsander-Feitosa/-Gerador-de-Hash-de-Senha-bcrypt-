from passlib.context import CryptContext
import getpass

# Configuração do contexto de criptografia (usando bcrypt)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def gerar_hash() -> None:
    """
    Solicita uma senha ao usuário (sem exibir na tela),
    gera o hash com bcrypt e exibe o resultado.
    """
    print("\n🔒 Gerador de Hash de Senha (bcrypt)\n")

    senha = getpass.getpass("Digite a senha para gerar o hash: ")

    if not senha.strip():
        print("⚠️ A senha não pode ser vazia.")
        return

    hash_gerado = pwd_context.hash(senha)

    print("\n✅ Hash gerado com sucesso!")
    print("Cole a linha abaixo no dicionário 'USUARIOS' do seu app:")
    print(f"'{hash_gerado}'\n")


if __name__ == "__main__":
    gerar_hash()
