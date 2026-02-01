import socket as s
from sys import exit

# Lista global para armazenar as portas abertas
portas_abertas = []


def port_scan(alvo, porta_i, porta_f):
    """
    Escaneia um intervalo de portas TCP em um alvo.
    """
    portas_abertas.clear()
    print(f"\nScanning target: {alvo}\n")

    for porta in range(porta_i, porta_f + 1):
        with s.socket(s.AF_INET, s.SOCK_STREAM) as sock:
            sock.settimeout(1)
            resultado = sock.connect_ex((alvo, porta))

            if resultado == 0:
                portas_abertas.append(porta)
                print(f"[OPEN] Porta {porta}")

    if portas_abertas:
        print(f"\nPortas abertas encontradas: {portas_abertas}")
    else:
        print("\nNenhuma porta aberta encontrada.")


def menu():
    """
    Exibe o menu principal.
    """
    print("\n==============================")
    print(" Port Scanner - Menu")
    print("==============================")
    print("1 - Scan de portas TCP")
    print("2 - Sair")
    print("==============================")


def executar_scan():
    """
    Coleta dados do usuário e executa o scan.
    """
    alvo = input("Informe o IP ou hostname do alvo: ")

    try:
        porta_i = int(input("Informe a porta inicial: "))
        porta_f = int(input("Informe a porta final: "))

        if porta_i > porta_f:
            print("Erro: porta inicial não pode ser maior que a porta final.")
            return

        port_scan(alvo, porta_i, porta_f)

    except ValueError:
        print("Erro: portas devem ser números inteiros.")


if __name__ == "__main__":

    while True:
        menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            executar_scan()
        elif opcao == "2":
            print("Encerrando o programa.")
            exit(0)
        else:
            print("Opção inválida. Tente novamente.")
