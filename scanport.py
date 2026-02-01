# Importa o módulo socket, usado para comunicação de rede
# O "as s" é só um apelido para deixar o código mais curto
import socket as s

# Importa argumentos de linha de comando (argv) e função exit
from sys import argv, exit

# Lista global para armazenar as portas que forem encontradas abertas
portas_abertas = []


def port_scan(alvo, porta_i, porta_f):
    """
    Função responsável por escanear um intervalo de portas TCP
    em um determinado alvo (IP ou hostname).

    :param alvo: IP ou hostname do alvo
    :param porta_i: Porta inicial do scan
    :param porta_f: Porta final do scan
    """

    # Exibe no terminal qual alvo está sendo escaneado
    print(f"Scanning... {alvo}")

    # Loop que percorre todas as portas no intervalo informado
    for porta in range(porta_i, porta_f + 1):

        # Cria um socket IPv4 (AF_INET) usando TCP (SOCK_STREAM)
        # O uso do 'with' garante que o socket será fechado automaticamente
        with s.socket(s.AF_INET, s.SOCK_STREAM) as sock:

            # Define o tempo máximo de espera (em segundos) para a conexão
            sock.settimeout(1)

            # Tenta se conectar ao alvo na porta atual
            # connect_ex retorna 0 se a conexão for bem-sucedida
            resultado = sock.connect_ex((alvo, porta))

            # Se o retorno for 0, a porta está aberta
            if resultado == 0:
                portas_abertas.append(porta)


# Garante que o código abaixo só será executado
# se o arquivo for rodado diretamente (não importado)
if __name__ == "__main__":

    # Verifica se a quantidade de argumentos está correta
    # argv[0] = nome do script
    # argv[1] = alvo
    # argv[2] = porta inicial
    # argv[3] = porta final
    if len(argv) != 4:
        print("Uso: python scanport.py <alvo> <porta_i> <porta_f>")
        print(argv)
        exit(1)

    # Lê os argumentos da linha de comando
    alvo = argv[1]
    porta_i = int(argv[2])
    porta_f = int(argv[3])

    # Executa o scan de portas
    port_scan(alvo, porta_i, porta_f)

    # Exibe no final a lista de portas abertas encontradas
    print("Open ports:", portas_abertas)
